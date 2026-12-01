"""Build the printable prospectus (A4 PDF) for the Downloads page.

Run from the site folder:  python3 -I _src/make_prospectus.py .
Images: JPEG/PNG copies in _src/print/img/ (WebP makes Chrome PDFs very large).
Writes _src/print/prospectus.html and prints it with headless Chrome to downloads/subh-sneh-iti-prospectus-2027-28.pdf.
Fees are deliberately not printed (the institute asked to keep "call for fees").
"""
import os, subprocess, sys

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
OUT_HTML = os.path.join(ROOT, "_src", "print", "prospectus.html")
OUT_PDF = os.path.join(ROOT, "downloads", "subh-sneh-iti-prospectus-2027-28.pdf")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
IMG = "img/"

TRADES = [("Fitter", "2 years (4 semesters)", "Class 10 pass with Science", "60", "NCVT"),
          ("Electrician", "2 years", "Class 10 pass with Science", "40", "NCVT"),
          ("Sewing Technology", "1 year", "Class 8 pass", "40", "ITI vocational trade"),
          ("COPA (Computer)", "1 year", "Class 10 pass", "Through our partner ITI; own seats coming soon", "NCVT")]
WHY = [("NCVT approved", "Fitter and Electrician trades"), ("Since 2012", "Training in Govind Nagar, Kanpur"), ("Placement cell", "Campus interviews and job fairs"),
       ("Easy to reach", "1 km from Govindpuri station, 1.5 km from Baradevi metro"), ("Girls &amp; boys", "All trades open to girls"), ("Scholarship help", "UP Government scholarship support")]
FACILITIES = ["Fitter workshop and engine training", "Electrical lab with wiring and test boards", "Sewing lab with sewing machines", "Computer lab with free Wi-Fi",
              "Free library for trainees", "Free yoga classes", "Health check-up camps and first aid", "Student council and clubs"]
RECRUITERS = ["Tata Motors", "Maruti Suzuki", "Hero MotoCorp", "L&amp;T", "Bajaj", "Honda", "TVS", "Yazaki", "Intas Pharmaceuticals", "Tanaka Precious Metals", "Blinkit", "TeamLease", "Team Plus HR", "Eduvantage", "SKH"]

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: "Helvetica Neue", Arial, sans-serif; color: #1f2937; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; }
.page:last-child { page-break-after: auto; }
.pad { padding: 16mm 16mm 22mm; }
.band { background: linear-gradient(135deg, #172554, #1e3a8a 55%, #1d4ed8); color: #fff; }
.foot { position: absolute; left: 0; right: 0; bottom: 0; padding: 4mm 16mm; background: #172554; color: #dbeafe; font-size: 9pt; display: flex; justify-content: space-between; }
h1, h2, h3 { margin: 0; font-family: Georgia, "Times New Roman", serif; }
h2 { font-size: 20pt; color: #172554; margin: 0 0 4mm; }
h2 small { display: block; font-family: "Helvetica Neue", Arial, sans-serif; font-size: 8pt; letter-spacing: .2em; text-transform: uppercase; color: #dc2626; margin-bottom: 1mm; }
p { font-size: 10.5pt; line-height: 1.55; margin: 0 0 3mm; }
.red { color: #dc2626; } .yellow { color: #fde047; }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; }
.grid3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 3mm; }
.card { border: 1px solid #e5e7eb; border-radius: 4mm; padding: 4mm; background: #fff; }
.card b { display: block; color: #172554; font-size: 11pt; }
.card span { font-size: 9.5pt; color: #4b5563; }
table { width: 100%; border-collapse: collapse; font-size: 10pt; margin-bottom: 5mm; }
th { background: #1e3a8a; color: #fff; text-align: left; padding: 2.5mm 3mm; }
td { padding: 2.5mm 3mm; border-bottom: 1px solid #e5e7eb; vertical-align: top; }
tr:nth-child(even) td { background: #f8fafc; }
ul.check { list-style: none; padding: 0; margin: 0 0 4mm; }
ul.check li { font-size: 10.5pt; padding: 1.2mm 0 1.2mm 7mm; position: relative; }
ul.check li::before { content: "\\2713"; position: absolute; left: 0; color: #16a34a; font-weight: 700; }
ol.steps { padding-left: 6mm; margin: 0 0 4mm; } ol.steps li { font-size: 10.5pt; margin-bottom: 1.6mm; }
.note { background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 4mm; padding: 4mm; font-size: 10pt; }
.chips span { display: inline-block; border: 1px solid #c7d2fe; background: #eef2ff; color: #1e3a8a; border-radius: 99px; padding: 1.2mm 3mm; margin: 0 1.5mm 1.8mm 0; font-size: 9.5pt; font-weight: 600; }
.photo { width: 100%; border-radius: 4mm; object-fit: cover; display: block; }
"""


def foot(n):
    return f'<div class="foot"><span>Subh Sneh Private ITI &middot; 126/28 S Block, Govind Nagar, Kanpur 208006 &middot; 8840315353</span><span>subhsnehiti.com &middot; {n}</span></div>'


def html():
    trades = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>" for a, b, c, d, e in TRADES)
    why = "".join(f'<div class="card"><b>{a}</b><span>{b}</span></div>' for a, b in WHY)
    fac = "".join(f"<li>{f}</li>" for f in FACILITIES)
    rec = "".join(f"<span>{r}</span>" for r in RECRUITERS)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Subh Sneh Private ITI: Prospectus 2027-28</title><style>{CSS}</style></head><body>

<section class="page band">
  <div class="pad" style="padding-bottom:0">
    <div style="display:flex;align-items:center;gap:5mm">
      <img src="{IMG}logo.png" alt="" style="width:22mm;height:22mm;background:#fff;border-radius:50%;padding:1.5mm">
      <div><h1 style="font-size:24pt">Subh Sneh Private ITI</h1><p style="margin:1mm 0 0;color:#bfdbfe">Govind Nagar, Kanpur &middot; NCVT approved trades &middot; SCVT code 2728 &middot; Since 2012</p></div>
    </div>
    <p style="margin:22mm 0 2mm;letter-spacing:.3em;text-transform:uppercase;font-size:10pt;color:#fde047;font-weight:700">Prospectus</p>
    <h1 style="font-size:46pt;line-height:1.05">Admission<br><span class="yellow">2027-28</span></h1>
    <p style="font-size:14pt;color:#dbeafe;margin-top:5mm;max-width:150mm">Fitter, Electrician and Sewing Technology training with placement support, open to girls and boys.</p>
    <div style="display:inline-block;background:#dc2626;border-radius:4mm;padding:4mm 6mm;margin-top:4mm"><b style="font-size:13pt">Admission: June 2027 &ndash; 28 August 2027</b></div>
  </div>
  <img src="{IMG}building-1600.jpg" alt="Subh Sneh ITI building" style="position:absolute;left:16mm;right:16mm;bottom:30mm;width:178mm;height:92mm;object-fit:cover;border-radius:5mm;border:2mm solid rgba(255,255,255,.25)">
  <div class="foot" style="background:#0f172a"><span>Call 8840315353 &middot; 7668045002 &middot; 6388880489</span><span>subhsnehiti.com</span></div>
</section>

<section class="page"><div class="pad">
  <h2><small>About us</small>Welcome to Subh Sneh ITI</h2>
  <p>Subh Sneh Private ITI is a recognised private Industrial Training Institute in Govind Nagar, Kanpur, near Nandlal Chauraha, running since 2012. We offer the NCVT-approved Fitter and Electrician trades and Sewing Technology, with COPA through a partner ITI. Our training combines theory with hands-on workshop practice, and our placement cell helps trainees with campus interviews, job fairs and apprenticeships.</p>
  <h2 style="margin-top:6mm"><small>Why Subh Sneh ITI</small>Why students choose us</h2>
  <div class="grid3" style="margin-bottom:6mm">{why}</div>
  <h2><small>Trades</small>Trades, duration and seats</h2>
  <table><thead><tr><th>Trade</th><th>Duration</th><th>Eligibility</th><th>Seats (2026-27)</th><th>Recognition</th></tr></thead><tbody>{trades}</tbody></table>
  <div class="grid3">
    <img class="photo" src="{IMG}02-fitter-workshop.jpg" alt="" style="height:38mm">
    <img class="photo" src="{IMG}04-electrical-lab.jpg" alt="" style="height:38mm">
    <img class="photo" src="{IMG}05-sewing-lab.jpg" alt="" style="height:38mm">
  </div>
</div>{foot(2)}</section>

<section class="page"><div class="pad">
  <h2><small>Admission</small>How to take admission</h2>
  <div class="grid2">
    <div class="card"><b>Online: UP SCVT merit</b>
      <ol class="steps"><li>Register on the UP SCVT portal (scvtup.in) and choose Subh Sneh ITI (ITI code 2728) and your trade.</li><li>Wait for the merit list (based on class 10 marks).</li><li>Check your allotment result.</li><li>Bring your documents to the institute for verification.</li></ol></div>
    <div class="card"><b>Offline: management seats</b>
      <ol class="steps"><li>Keep your documents ready.</li><li>Visit the institute: 126/28 S Block, Govind Nagar, Kanpur.</li><li>Collect the admission form from the principal&rsquo;s office.</li><li>Fill in and submit the form.</li></ol></div>
  </div>
  <h2 style="margin-top:7mm"><small>Checklist</small>Documents for admission</h2>
  <ul class="check"><li>Aadhaar card</li><li>Class 10 marksheet (class 8 for Sewing Technology)</li><li>4 passport-size photos</li></ul>
  <h2><small>Scholarship</small>UP Government scholarship</h2>
  <p>Students of all categories can apply. As per government rules, approximately the whole tuition fee is reimbursed. Registration usually opens around 1 July. Keep these ready: income certificate (latest), online caste certificate, Aadhaar card, admission registration number, admission fee slip, passport-size photo, high school certificate and bank account details.</p>
  <div class="note"><b>Fees:</b> the tuition fee is set each year by NCVT/DGT and the government. Call 8840315353 or 7668045002 for this session&rsquo;s fee.</div>
  <h2 style="margin-top:7mm"><small>Campus</small>Facilities</h2>
  <ul class="check" style="columns:2;column-gap:8mm">{fac}</ul>
</div>{foot(3)}</section>

<section class="page"><div class="pad">
  <h2><small>Placements</small>Placement and apprenticeships</h2>
  <p>Our placement cell organises campus interviews and job fairs and helps trainees apply for apprenticeships. More than 25 companies came to our Rojgar Mela 2025 and more than 20 to the Mega Job Fair 2026.</p>
  <p style="margin-top:4mm"><b>Companies where our trainees have been placed include:</b></p>
  <div class="chips" style="margin-bottom:6mm">{rec}</div>
  <img class="photo" src="{IMG}08-job-fair.jpg" alt="" style="height:62mm;margin-bottom:7mm">
  <h2><small>Contact</small>Visit us</h2>
  <div class="grid2">
    <div class="card"><b>Address</b><span>126/28 S Block, Govind Nagar, Kanpur, Uttar Pradesh 208006<br>Near Nandlal Chauraha</span></div>
    <div class="card"><b>Phone</b><span>8840315353 (admissions, also WhatsApp)<br>7668045002 &middot; 6388880489</span></div>
    <div class="card"><b>Office hours</b><span>Monday to Saturday, 10:00 AM &ndash; 5:30 PM</span></div>
    <div class="card"><b>How to reach</b><span>About 1 km from Govindpuri railway station, 1.5 km from Baradevi metro and about 5 km from Kanpur Central.</span></div>
  </div>
  <div class="note" style="margin-top:6mm;text-align:center"><b>Website:</b> subhsnehiti.com &nbsp;&middot;&nbsp; <b>Email:</b> subhsnehiti@gmail.com</div>
</div>{foot(4)}</section>
</body></html>"""


if __name__ == "__main__":
    os.makedirs(os.path.dirname(OUT_HTML), exist_ok=True)
    os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)
    open(OUT_HTML, "w", encoding="utf-8").write(html())
    profile = os.path.join(os.environ.get("TMPDIR", "/tmp"), "ss-prospectus-chrome")
    r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", f"--user-data-dir={profile}", "--no-pdf-header-footer",
                        "--virtual-time-budget=5000", f"--print-to-pdf={OUT_PDF}", "file://" + OUT_HTML], capture_output=True, text=True, timeout=120)
    if not os.path.exists(OUT_PDF):
        sys.exit("Chrome did not write the PDF:\n" + r.stderr[-2000:])
    print(f"wrote {os.path.relpath(OUT_PDF, ROOT)} ({os.path.getsize(OUT_PDF) // 1024} KB)")
