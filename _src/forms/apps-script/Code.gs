/**
 * Subh Sneh ITI - admission enquiry backend (Google Apps Script web app).
 *
 * The website's enquiry form (admission-enquiry.html) and homepage callback form send their details here
 * (see all/forms.js). Each one is checked again, saved as a new row in this Google Sheet, emailed to the
 * institute, and answered with an enquiry number (SS-1001, SS-1002, ...) that the student sees on screen.
 *
 * Setup (5 minutes, once): see SETUP.md next to this file.
 *   1. Open the Google Sheet > Extensions > Apps Script, paste this file, save.
 *   2. Run setup() once and allow the permissions.
 *   3. Deploy > New deployment > Web app: Execute as "Me", Who has access "Anyone". Copy the /exec URL.
 *   4. Paste that URL into ENDPOINT at the top of all/forms.js on the website.
 */

// ---------------------------------------------------------------- settings you may change
const SHEET_NAME = 'Enquiries';
const EXTRA_EMAILS = '';          // more people to email, separated by commas. The sheet owner always gets the email.
const SEND_EMAIL = true;
const REF_PREFIX = 'SS-';
const FIRST_NUMBER = 1001;
const TIMEZONE = 'Asia/Kolkata';
const REPEAT_DAYS = 30;           // the same mobile number again within this many days is marked "Repeat of SS-..."

// ---------------------------------------------------------------- must match the website's options
// (all/forms.js, enquiry_page() in _src/build_extra.py and the callback form in index.html)
const ALLOWED = {
  form: ['enquiry', 'callback'],
  trades: ['Fitter', 'Electrician', 'Sewing Technology', 'COPA', 'Not sure'],
  qualification: ['Class 8 pass', 'Class 10 pass', 'Class 12 pass', 'Diploma / graduate', 'Appearing in class 10 or 12'],
  role: ['Student', 'Parent / guardian'],
  topics: ['Admission & eligibility', 'Fees & scholarship', 'Trade & course details', 'Placement & jobs', 'Campus & facilities'],
  call_time: ['Any time', 'Morning (10 AM - 1 PM)', 'Afternoon (1 PM - 5:30 PM)'],
};
const STATUSES = ['New', 'Called', 'Interested', 'Visited campus', 'Admitted', 'Not interested', 'Wrong number', 'Check (possible spam)'];
const HEADERS = ['Enquiry no', 'Received', 'Form', 'Status', 'Student name', 'Mobile', 'WhatsApp', 'Filled by', 'Trade(s)', 'Class passed',
  'Village / area and city', 'PIN', 'Wants to know', 'Question', 'Best time to call', 'Repeat of', 'Page', 'Came from', 'Campaign', 'Staff notes'];

// ---------------------------------------------------------------- web app
function doGet() {
  return json_({ ok: true, service: 'Subh Sneh ITI enquiry form', time: new Date().toISOString() });
}

function doPost(e) {
  let p;
  try {
    const raw = (e && e.postData && e.postData.contents) || '';
    if (raw.length > 20000) return json_({ ok: false, error: 'bad_request' });
    p = JSON.parse(raw);
  } catch (err) {
    return json_({ ok: false, error: 'bad_request' });
  }
  if (!p || typeof p !== 'object' || Array.isArray(p)) return json_({ ok: false, error: 'bad_request' });
  if (p.website) return json_({ ok: true, ref: '' });            // hidden spam-trap box was filled: say thanks, keep nothing

  const d = clean_(p);
  const bad = check_(d);
  if (Object.keys(bad).length) return json_({ ok: false, error: 'invalid', fields: bad });
  if (tooMany_(d.mobile)) return json_({ ok: false, error: 'too_many' });

  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  let ref, repeatOf, sheet;
  try {
    sheet = sheet_();
    repeatOf = findRepeat_(sheet, d.mobile);
    ref = nextRef_();
    sheet.appendRow(row_(ref, d, repeatOf));
  } finally {
    lock.releaseLock();
  }
  if (SEND_EMAIL) {
    try { notify_(ref, d, repeatOf, sheet); } catch (err) { console.error('Email not sent: ' + err); } // the row is already saved
  }
  return json_({ ok: true, ref: ref });
}

// ---------------------------------------------------------------- run these from the Apps Script editor
/** Run once after pasting the code: prepares the sheet and asks for the permissions. */
function setup() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  if (!ss) throw new Error('Open Apps Script from the Google Sheet (Extensions > Apps Script) and run setup() again.');
  ss.setSpreadsheetTimeZone(TIMEZONE);
  PropertiesService.getScriptProperties().setProperty('SHEET_ID', ss.getId());
  const sh = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME, 0);
  format_(sh);
  const blank = ss.getSheetByName('Sheet1');
  if (blank && blank.getSheetId() !== sh.getSheetId() && blank.getLastRow() === 0) ss.deleteSheet(blank);
  MailApp.getRemainingDailyQuota(); // makes Google ask for the email permission now, not on the first enquiry
  Logger.log('Ready. Enquiries go to the "' + SHEET_NAME + '" tab and are emailed to: ' + recipients_());
}

/** Optional: adds one test enquiry (and sends the email) so you can check everything works. Delete the row afterwards. */
function testEnquiry() {
  const res = doPost({ postData: { contents: JSON.stringify({
    form: 'enquiry', name: 'Test Student', mobile: '9876500000', whatsapp: '9876500000', role: 'Student', trades: ['Fitter'],
    qualification: 'Class 10 pass', address: 'Govind Nagar, Kanpur', pin: '208006', topics: ['Fees & scholarship'],
    message: 'This is a test from the Apps Script editor.', call_time: 'Any time', consent: true, page: '/admission-enquiry.html', t: 60000,
  }) } });
  Logger.log(res.getContent());
}

// ---------------------------------------------------------------- helpers
function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

function mobile_(v) {
  let m = String(v == null ? '' : v).replace(/\D/g, '');
  if (m.length === 12 && m.slice(0, 2) === '91') m = m.slice(2);
  else if (m.length === 11 && m.charAt(0) === '0') m = m.slice(1);
  return m;
}

function okMobile_(m) {
  return /^[6-9]\d{9}$/.test(m) && !/^(\d)\1{9}$/.test(m);
}

function clean_(p) {
  const s = (v, max) => String(v == null ? '' : v).replace(/[\u0000-\u001f\u007f]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, max);
  const one = (v, list) => (list.indexOf(v) >= 0 ? v : '');
  const many = (v, list) => (Array.isArray(v) ? v : []).map(x => s(x, 80)).filter((x, i, a) => list.indexOf(x) >= 0 && a.indexOf(x) === i);
  const mobile = mobile_(p.mobile);
  return {
    form: one(p.form, ALLOWED.form) || 'enquiry',
    name: s(p.name, 60),
    mobile: mobile,
    whatsapp: mobile_(p.whatsapp) || mobile,
    role: one(p.role, ALLOWED.role),
    trades: many(p.trades, ALLOWED.trades),
    qualification: one(p.qualification, ALLOWED.qualification),
    address: s(p.address, 200),
    pin: String(p.pin == null ? '' : p.pin).replace(/\D/g, '').slice(0, 6),
    topics: many(p.topics, ALLOWED.topics),
    message: String(p.message == null ? '' : p.message).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/g, '').trim().slice(0, 1000),
    call_time: one(p.call_time, ALLOWED.call_time),
    consent: p.consent === true,
    page: s(p.page, 120),
    from: s(p.from, 120),
    utm: s(p.utm, 120),
    fast: typeof p.t === 'number' && p.t < 1500,   // filled in under 1.5 seconds: probably a bot, kept but marked for checking
  };
}

function check_(d) {
  const bad = {};
  const letters = (d.name.match(/[A-Za-zऀ-ॿ]/g) || []).length;
  if (!/^[A-Za-zऀ-ॿ][A-Za-zऀ-ॿ‌‍ .'-]{1,59}$/.test(d.name) || letters < 2) bad.name = 'name';
  if (!okMobile_(d.mobile)) bad.mobile = 'mobile';
  if (!okMobile_(d.whatsapp)) bad.whatsapp = 'whatsapp';
  if (!d.trades.length) bad[d.form === 'callback' ? 'trade' : 'trades'] = d.form === 'callback' ? 'trade' : 'trades';
  if (d.form === 'enquiry') {
    if (!d.qualification) bad.qualification = 'qualification';
    if (d.address.length < 3) bad.address = 'address';
    if (!d.consent) bad.consent = 'consent';
  }
  if (d.pin && !/^[1-9]\d{5}$/.test(d.pin)) bad.pin = 'pin';
  return bad;
}

/** At most 5 sends per mobile number in 10 minutes, and 60 per minute in total. */
function tooMany_(mobile) {
  const cache = CacheService.getScriptCache();
  const key = 'm' + mobile;
  const n = Number(cache.get(key) || 0);
  if (n >= 5) return true;
  cache.put(key, String(n + 1), 600);
  const g = 'g' + Math.floor(Date.now() / 60000);
  const gn = Number(cache.get(g) || 0);
  if (gn >= 60) return true;
  cache.put(g, String(gn + 1), 120);
  return false;
}

function sheet_() {
  const id = PropertiesService.getScriptProperties().getProperty('SHEET_ID');
  const ss = id ? SpreadsheetApp.openById(id) : SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(SHEET_NAME);
  if (!sh) { sh = ss.insertSheet(SHEET_NAME, 0); format_(sh); }
  return sh;
}

function format_(sh) {
  sh.getRange(1, 1, 1, HEADERS.length).setValues([HEADERS]).setFontWeight('bold').setBackground('#172554').setFontColor('#ffffff').setVerticalAlignment('middle');
  sh.setFrozenRows(1);
  [100, 135, 80, 160, 170, 110, 110, 125, 170, 165, 220, 75, 220, 260, 160, 95, 150, 150, 140, 240].forEach((w, i) => sh.setColumnWidth(i + 1, w));
  const rows = Math.max(sh.getMaxRows() - 1, 1);
  sh.getRange(2, 2, rows, 1).setNumberFormat('dd-mmm-yyyy hh:mm');
  sh.getRange(2, 4, rows, 1).setDataValidation(SpreadsheetApp.newDataValidation().requireValueInList(STATUSES, true).setAllowInvalid(true).build());
  sh.getRange(2, 14, rows, 1).setWrap(true);
  const status = sh.getRange('D2:D');
  sh.setConditionalFormatRules([
    SpreadsheetApp.newConditionalFormatRule().whenTextEqualTo('New').setBackground('#fef3c7').setBold(true).setRanges([status]).build(),
    SpreadsheetApp.newConditionalFormatRule().whenTextEqualTo('Admitted').setBackground('#dcfce7').setRanges([status]).build(),
    SpreadsheetApp.newConditionalFormatRule().whenTextStartsWith('Check').setBackground('#fee2e2').setRanges([status]).build(),
  ]);
}

/** Enquiry number of an earlier row with the same mobile in the last REPEAT_DAYS days, or ''. */
function findRepeat_(sh, mobile) {
  const last = sh.getLastRow();
  if (last < 2) return '';
  const n = Math.min(1000, last - 1);
  const values = sh.getRange(last - n + 1, 1, n, 6).getValues();
  const since = Date.now() - REPEAT_DAYS * 86400000;
  for (let i = values.length - 1; i >= 0; i--) {
    const ref = values[i][0], when = values[i][1], mob = values[i][5];
    if (String(mob).replace(/\D/g, '') === mobile && when instanceof Date && when.getTime() >= since) return String(ref);
  }
  return '';
}

function nextRef_() {
  const props = PropertiesService.getScriptProperties();
  const n = Number(props.getProperty('NEXT_NUMBER') || FIRST_NUMBER);
  props.setProperty('NEXT_NUMBER', String(n + 1));
  return REF_PREFIX + n;
}

/** Text typed by the public must never become a spreadsheet formula. */
function text_(v) {
  v = String(v == null ? '' : v);
  return /^[=+\-@\t\r]/.test(v) ? "'" + v : v;
}

function row_(ref, d, repeatOf) {
  return [ref, new Date(), d.form === 'callback' ? 'Callback' : 'Enquiry', d.fast ? 'Check (possible spam)' : 'New',
    text_(d.name), "'" + d.mobile, "'" + d.whatsapp, d.role, d.trades.join(', '), d.qualification,
    text_(d.address), d.pin ? "'" + d.pin : '', d.topics.join(', '), text_(d.message), d.call_time, repeatOf,
    text_(d.page), text_(d.from), text_(d.utm), ''];
}

function recipients_() {
  const list = [Session.getEffectiveUser().getEmail()].concat(EXTRA_EMAILS.split(','));
  return list.map(x => String(x || '').trim()).filter((x, i, a) => x && a.indexOf(x) === i).join(',');
}

function notify_(ref, d, repeatOf, sh) {
  const to = recipients_();
  if (!to) return;
  const nice = m => m.replace(/^(\d{5})(\d{5})$/, '$1 $2');
  const esc = v => String(v).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const kind = d.form === 'callback' ? 'Callback request' : 'New admission enquiry';
  const subject = `${kind} ${ref}: ${d.name} (${d.trades.join(', ') || 'no trade chosen'})${repeatOf ? ' [repeat]' : ''}`;
  const rows = [
    ['Enquiry no', ref + (repeatOf ? ` (repeat of ${repeatOf})` : '')], ['Student name', d.name], ['Mobile', nice(d.mobile)],
    ['WhatsApp', d.whatsapp !== d.mobile ? nice(d.whatsapp) : ''], ['Filled by', d.role], ['Trade(s)', d.trades.join(', ')],
    ['Class passed', d.qualification], ['Village / area and city', d.address + (d.pin ? ' - ' + d.pin : '')], ['Wants to know', d.topics.join(', ')],
    ['Question', d.message], ['Best time to call', d.call_time], ['Page', d.page + (d.from ? ` (came from ${d.from})` : '')], ['Campaign', d.utm],
  ].filter(r => r[1]);
  const reply = 'https://wa.me/91' + d.whatsapp + '?text=' + encodeURIComponent(`Namaste ${d.name}, this is Subh Sneh ITI, Govind Nagar, Kanpur. Thank you for your enquiry (${ref}).`);
  const html = `<div style="font-family:Arial,sans-serif;font-size:14px;color:#111827;max-width:620px">
    <p style="font-size:17px;margin:0 0 12px"><b>${esc(kind)} ${esc(ref)}</b>${repeatOf ? ' <span style="color:#b45309">(repeat of ' + esc(repeatOf) + ')</span>' : ''}</p>
    <p style="margin:0 0 16px"><a href="tel:+91${d.mobile}" style="background:#172554;color:#fff;padding:9px 14px;border-radius:8px;text-decoration:none;font-weight:bold">Call ${nice(d.mobile)}</a>
    &nbsp; <a href="${reply}" style="background:#15803d;color:#fff;padding:9px 14px;border-radius:8px;text-decoration:none;font-weight:bold">Reply on WhatsApp</a></p>
    <table cellpadding="7" style="border-collapse:collapse;width:100%">${rows.map(r =>
      `<tr><td style="color:#6b7280;border-bottom:1px solid #e5e7eb;width:38%;vertical-align:top">${esc(r[0])}</td><td style="border-bottom:1px solid #e5e7eb"><b>${esc(r[1]).replace(/\n/g, '<br>')}</b></td></tr>`).join('')}</table>
    <p style="margin:16px 0 0"><a href="${sh.getParent().getUrl()}">Open the enquiries sheet</a> and set the Status after calling.</p></div>`;
  const body = rows.map(r => r[0] + ': ' + r[1]).join('\n') + '\n\nCall: +91' + d.mobile + '\nWhatsApp: ' + reply + '\nSheet: ' + sh.getParent().getUrl();
  MailApp.sendEmail({ to: to, subject: subject, body: body, htmlBody: html, name: 'Subh Sneh ITI website' });
}
