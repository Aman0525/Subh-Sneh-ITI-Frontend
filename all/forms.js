/* Subh Sneh ITI - admission enquiry and callback forms.
 *
 * Every <form data-ss-form="enquiry|callback"> on the page is handled here: it checks the details,
 * sends them to the institute's Google Sheet (a Google Apps Script web app, see _src/forms/SETUP.md)
 * and shows the enquiry number. Until ENDPOINT is filled in, or if sending fails, the student can send
 * the same details on WhatsApp with one tap, so no enquiry is ever lost.
 */
(function () {
    'use strict';

    // Paste the Google Apps Script web app URL here (it ends with /exec). Empty = WhatsApp only.
    var ENDPOINT = '';
    var WA_NUMBER = '916388880489';
    var TIMEOUT_MS = 20000;

    var forms = document.querySelectorAll('form[data-ss-form]');
    if (!forms.length || !document.addEventListener) return;

    var STARTED = Date.now();
    var TRADE_KEYS = { fitter: 'Fitter', electrician: 'Electrician', sewing: 'Sewing Technology', copa: 'COPA' };
    var NEED_CLASS_10 = ['Fitter', 'Electrician', 'COPA'];
    var MSG = {
        name: 'Enter the full name in letters · पूरा नाम अक्षरों में लिखें',
        mobile: 'Enter a valid 10-digit mobile number · सही 10 अंकों का मोबाइल नंबर लिखें',
        whatsapp: 'Enter a valid 10-digit WhatsApp number · सही व्हाट्सऐप नंबर लिखें',
        trades: 'Choose at least one trade · कम से कम एक ट्रेड चुनें',
        trade: 'Choose a trade · ट्रेड चुनें',
        qualification: 'Choose your class · अपनी कक्षा चुनें',
        address: 'Enter your village / area and city · गाँव / मोहल्ला और शहर लिखें',
        pin: 'PIN code has 6 digits · पिन कोड 6 अंकों का होता है',
        message: 'Please keep it under 1000 letters · 1000 अक्षरों से कम लिखें',
        consent: 'Please tick this box so we can contact you · संपर्क की अनुमति के लिए टिक करें'
    };

    // ---------------------------------------------------------------- helpers
    function $(root, sel) { return root.querySelector(sel); }
    function $all(root, sel) { return Array.prototype.slice.call(root.querySelectorAll(sel)); }
    function clean(s) { return String(s == null ? '' : s).replace(/\s+/g, ' ').replace(/^ | $/g, ''); }

    function query() {
        var out = {};
        location.search.replace(/^\?/, '').split('&').forEach(function (kv) {
            if (!kv) return;
            var i = kv.indexOf('=');
            var k = decodeURIComponent((i < 0 ? kv : kv.slice(0, i)).replace(/\+/g, ' '));
            out[k] = i < 0 ? '' : decodeURIComponent(kv.slice(i + 1).replace(/\+/g, ' '));
        });
        return out;
    }
    var Q = query();

    function normMobile(s) {
        var d = String(s || '').replace(/\D/g, '');
        if (d.length === 12 && d.slice(0, 2) === '91') d = d.slice(2);
        else if (d.length === 11 && d.charAt(0) === '0') d = d.slice(1);
        return d;
    }
    function okMobile(d) { return /^[6-9]\d{9}$/.test(d) && !/^(\d)\1{9}$/.test(d); }

    function normName(s) {
        s = clean(s);
        // fix ALL CAPS / all small typing, leave mixed case (and Hindi) as typed
        if (s && (s === s.toLowerCase() || s === s.toUpperCase())) {
            s = s.toLowerCase().replace(/(^|[\s.'-])([a-z])/g, function (m, p, c) { return p + c.toUpperCase(); });
        }
        return s;
    }
    function okName(s) {
        // Latin or Hindi letters; Hindi keyboards may add invisible joiners (U+200C/U+200D)
        return /^[A-Za-zऀ-ॿ][A-Za-zऀ-ॿ‌‍ .'-]{1,59}$/.test(s) && (s.match(/[A-Za-zऀ-ॿ]/g) || []).length >= 2;
    }

    function field(form, name) { return form.elements[name] || null; }
    function value(form, name) { var el = field(form, name); return el && 'value' in el ? el.value : ''; }
    function checked(form, name) {
        return $all(form, 'input[name="' + name + '"]').filter(function (i) { return i.checked; }).map(function (i) { return i.value; });
    }

    // ---------------------------------------------------------------- errors
    function errBox(form, name) { return $(form, '[data-err="' + name + '"]'); }
    function targets(form, name) {
        var group = $(form, '[data-group="' + name + '"]');
        return group ? [group] : $all(form, '[name="' + name + '"]');
    }
    function setError(form, name, code) {
        var box = errBox(form, name);
        if (box) { box.textContent = MSG[code || name] || MSG[name] || ''; box.hidden = false; box.classList.remove('hidden'); }
        targets(form, name).forEach(function (el) { el.setAttribute('aria-invalid', 'true'); });
    }
    function clearError(form, name) {
        var box = errBox(form, name);
        if (box) { box.textContent = ''; box.hidden = true; box.classList.add('hidden'); }
        targets(form, name).forEach(function (el) { el.removeAttribute('aria-invalid'); });
    }

    // ---------------------------------------------------------------- read + check the form
    function collect(form) {
        var type = form.getAttribute('data-ss-form');
        var waSame = field(form, 'wa_same');
        var p = {
            form: type,
            name: normName(value(form, 'name')),
            mobile: normMobile(value(form, 'mobile')),
            whatsapp: '',
            role: value(form, 'role') || '',
            trades: type === 'callback' ? (value(form, 'trade') ? [value(form, 'trade')] : []) : checked(form, 'trades'),
            qualification: value(form, 'qualification') || '',
            address: clean(value(form, 'address')),
            pin: String(value(form, 'pin') || '').replace(/\D/g, ''),
            topics: checked(form, 'topics'),
            message: String(value(form, 'message') || '').replace(/^\s+|\s+$/g, ''),
            call_time: value(form, 'call_time') || '',
            consent: field(form, 'consent') ? !!field(form, 'consent').checked : true,
            page: location.pathname,
            from: '',
            utm: ['utm_source', 'utm_medium', 'utm_campaign'].map(function (k) { return Q[k] || ''; }).join('/').replace(/^\/+$/, ''),
            lang: document.documentElement.lang || 'en',
            website: value(form, 'website'),
            t: Date.now() - STARTED
        };
        if (waSame) p.whatsapp = waSame.checked ? p.mobile : normMobile(value(form, 'whatsapp'));
        try {
            var r = document.referrer ? new URL(document.referrer) : null;
            if (r && r.host === location.host && r.pathname !== location.pathname) p.from = r.pathname;
        } catch (e) { /* old browser */ }
        return p;
    }

    function problems(form, p) {
        var bad = {};
        var has = function (n) { return !!field(form, n) || !!$(form, '[data-group="' + n + '"]'); };
        if (!okName(p.name)) bad.name = 'name';
        if (!okMobile(p.mobile)) bad.mobile = 'mobile';
        if (field(form, 'wa_same') && !field(form, 'wa_same').checked && !okMobile(p.whatsapp)) bad.whatsapp = 'whatsapp';
        if (p.form === 'callback') { if (!p.trades.length) bad.trade = 'trade'; }
        else if (has('trades') && !p.trades.length) bad.trades = 'trades';
        if (has('qualification') && !p.qualification) bad.qualification = 'qualification';
        if (has('address') && (p.address.length < 3 || p.address.length > 200)) bad.address = 'address';
        if (p.pin && !/^[1-9]\d{5}$/.test(p.pin)) bad.pin = 'pin';
        if (p.message.length > 1000) bad.message = 'message';
        if (!p.consent) bad.consent = 'consent';
        return bad;
    }

    // ---------------------------------------------------------------- WhatsApp message with the same details
    function waLink(p, ref) {
        var L = ['Hello, I want admission information at Subh Sneh ITI.'];
        if (ref) L.push('Enquiry no: ' + ref);
        L.push('Name: ' + p.name, 'Mobile: ' + p.mobile);
        if (p.whatsapp && p.whatsapp !== p.mobile) L.push('WhatsApp: ' + p.whatsapp);
        if (p.trades.length) L.push('Trade: ' + p.trades.join(', '));
        if (p.qualification) L.push('Class: ' + p.qualification);
        if (p.address) L.push('Address: ' + p.address + (p.pin ? ' - ' + p.pin : ''));
        if (p.topics.length) L.push('Want to know: ' + p.topics.join(', '));
        if (p.message) L.push('Question: ' + p.message.slice(0, 400));
        return 'https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(L.join('\n'));
    }

    // ---------------------------------------------------------------- sending
    function send(p) {
        var ctrl = window.AbortController ? new AbortController() : null;
        var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, TIMEOUT_MS);
        var body = JSON.stringify(p);
        // a plain-text body keeps this a "simple" request, so Google answers without a CORS pre-check
        return fetch(ENDPOINT, { method: 'POST', body: body, credentials: 'omit', redirect: 'follow', signal: ctrl ? ctrl.signal : undefined })
            .then(function (r) { clearTimeout(timer); if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); },
                  function (e) { clearTimeout(timer); throw e; });
    }

    // ---------------------------------------------------------------- page states
    function show(el, on) { if (!el) return; el.hidden = !on; el.classList.toggle('hidden', !on); }

    function busy(form, on) {
        var btn = $(form, '[data-ss-submit]'), label = $(form, '[data-ss-label]');
        if (!btn) return;
        btn.disabled = on;
        btn.setAttribute('aria-busy', String(on));
        show($(form, '[data-ss-spinner]'), on);
        if (label) {
            if (on) { label.setAttribute('data-idle', label.textContent); label.textContent = 'Sending… · भेजा जा रहा है…'; }
            else if (label.getAttribute('data-idle')) label.textContent = label.getAttribute('data-idle');
        }
    }

    function finish(form, panel, p, ref) {
        show($(form, '[data-ss-fields]'), false);
        $all(form, '[data-ss-ref]').forEach(function (el) { el.textContent = ref || ''; });
        $all(form, '[data-ss-ref-row]').forEach(function (el) { show(el, !!ref); });
        $all(form, '[data-ss-mobile-out]').forEach(function (el) { el.textContent = p.mobile.replace(/^(\d{5})(\d{5})$/, '$1 $2'); });
        $all(form, '[data-ss-wa]').forEach(function (a) { a.href = waLink(p, ref); });
        show(panel, true);
        var title = $(panel, '[data-ss-focus]') || panel;
        if (!title.hasAttribute('tabindex')) title.setAttribute('tabindex', '-1');
        title.focus();
        if (panel.scrollIntoView) panel.scrollIntoView({ block: 'center', behavior: 'smooth' });
    }

    // ---------------------------------------------------------------- set up one form
    function setup(form) {
        var type = form.getAttribute('data-ss-form');
        var tried = false;
        form.setAttribute('novalidate', '');

        // trade from the link, e.g. admission-enquiry.html?trade=fitter
        var pre = TRADE_KEYS[(Q.trade || '').toLowerCase()];
        if (pre) {
            $all(form, 'input[name="trades"]').forEach(function (i) { if (i.value === pre) i.checked = true; });
            var sel = field(form, 'trade');
            if (sel && sel.tagName === 'SELECT') sel.value = pre;
        }

        // WhatsApp-only mode until the Google Sheet link is added
        if (!ENDPOINT) {
            var lbl = $(form, '[data-ss-label]');
            if (lbl && lbl.getAttribute('data-wa-label')) lbl.textContent = lbl.getAttribute('data-wa-label');
            show($(form, '[data-ss-wa-note]'), true);
        }

        // separate WhatsApp number only when it is not the same as the mobile number
        var waSame = field(form, 'wa_same'), waBox = $(form, '[data-ss-wa-field]');
        function syncWa() { if (waSame && waBox) { show(waBox, !waSame.checked); if (waSame.checked) clearError(form, 'whatsapp'); } }
        if (waSame) { waSame.addEventListener('change', syncWa); syncWa(); }

        // gentle eligibility note: class 8 pass can join Sewing Technology only
        var hint = $(form, '[data-ss-hint]');
        function syncHint() {
            if (!hint) return;
            var q = value(form, 'qualification'), t = checked(form, 'trades');
            show(hint, q === 'Class 8 pass' && t.some(function (x) { return NEED_CLASS_10.indexOf(x) >= 0; }));
        }
        syncHint();

        // tidy values as people leave a field, and re-check fields that already showed an error
        form.addEventListener('focusout', function (e) {
            var el = e.target;
            if (!el || !el.name) return;
            if (el.name === 'name' && el.value) el.value = normName(el.value);
            if ((el.name === 'mobile' || el.name === 'whatsapp') && el.value) {
                var d = normMobile(el.value);
                if (d.length === 10) el.value = d;
            }
            if (tried || el.getAttribute('aria-invalid') === 'true') recheck(el.name);
        });
        form.addEventListener('change', function (e) {
            var n = e.target && e.target.name;
            if (n === 'trades' || n === 'qualification') syncHint();
            if (n && (tried || errBox(form, n) && !errBox(form, n).hidden)) recheck(n);
        });
        form.addEventListener('input', function (e) {
            var n = e.target && e.target.name;
            if (n && e.target.getAttribute('aria-invalid') === 'true') recheck(n);
        });

        function recheck(name) {
            var p = collect(form), bad = problems(form, p);
            var key = name === 'wa_same' ? 'whatsapp' : name;
            if (bad[key]) setError(form, key, bad[key]); else clearError(form, key);
        }

        form.addEventListener('submit', function (e) {
            e.preventDefault();
            if (form.getAttribute('data-busy') === '1') return;
            tried = true;
            var p = collect(form), bad = problems(form, p), first = null;
            ['name', 'mobile', 'whatsapp', 'trades', 'trade', 'qualification', 'address', 'pin', 'message', 'consent'].forEach(function (n) {
                if (bad[n]) { setError(form, n, bad[n]); if (!first) first = n; } else clearError(form, n);
            });
            show($(form, '[data-ss-fail]'), false);
            if (first) {
                var el = $(form, '[name="' + first + '"]');
                if (el) { el.focus(); if (el.scrollIntoView) el.scrollIntoView({ block: 'center', behavior: 'smooth' }); }
                return;
            }
            if (p.website) { finish(form, $(form, '[data-ss-done]'), p, ''); return; } // filled by a bot: pretend it worked

            if (!ENDPOINT) {
                var url = waLink(p, '');
                finish(form, $(form, '[data-ss-wa-panel]'), p, '');
                try { window.open(url, '_blank', 'noopener'); } catch (err) { /* the button in the panel still works */ }
                return;
            }

            form.setAttribute('data-busy', '1');
            busy(form, true);
            send(p).then(function (res) {
                form.removeAttribute('data-busy');
                busy(form, false);
                if (res && res.ok) { finish(form, $(form, '[data-ss-done]'), p, res.ref || ''); return; }
                if (res && res.error === 'invalid' && res.fields) {
                    var firstBad = null;
                    Object.keys(res.fields).forEach(function (n) { setError(form, n, res.fields[n]); if (!firstBad) firstBad = n; });
                    var f = firstBad && $(form, '[name="' + firstBad + '"]');
                    if (f) f.focus();
                    return;
                }
                throw new Error(res && res.error || 'failed');
            }).catch(function () {
                form.removeAttribute('data-busy');
                busy(form, false);
                var fail = $(form, '[data-ss-fail]');
                $all(form, '[data-ss-wa-fail]').forEach(function (a) { a.href = waLink(p, ''); });
                show(fail, true);
                if (fail) { fail.setAttribute('tabindex', '-1'); fail.focus(); }
            });
        });
        form.setAttribute('data-ready', type);
    }

    Array.prototype.forEach.call(forms, setup);
})();
