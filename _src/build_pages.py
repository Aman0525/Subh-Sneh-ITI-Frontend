"""Generate the inner pages of subhsnehiti.com on the homepage design.
Run from the site folder:   python3 _src/build_pages.py .
then rebuild the CSS (command in _src/tailwind.config.js).
Content comes from the old pages, the institute's slides and the homepage. Edit text HERE, not in the
generated HTML (it is overwritten). Trade pages are built separately by _src/build_trades.py."""
import os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitekit import *  # noqa: F401,F403

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
site = Site(ROOT)
DRIVE_PLACED = "https://drive.google.com/file/d/1_10cNxWUSJ1wcEfhBpd9Z6v9C8P3oYju/view?usp=sharing"
SCVT = "https://www.scvtup.in/"
UP_SCHOLARSHIP = "https://scholarship.up.gov.in/"
APPRENTICE = "https://www.apprenticeshipindia.gov.in/"
JUSTDIAL = "https://www.justdial.com/Kanpur/Subh-Sneh-Iti-Near-Nandlal-Chauraha-Govind-Nagar/0512PX512-X512-190604143758-P7F7_BZDET"
SULEKHA = "https://www.sulekha.com/subh-sneh-iti-govind-nagar-kanpur-contact-address"

HOME = ("Home", "/")
CR_ABOUT, CR_ADM, CR_PLACE, CR_SCH, CR_FAC, CR_GAL = ("About", None), ("Admission", None), ("Placements", None), ("Scholarship", None), ("Facilities", None), ("Gallery", None)

EVENTS = {  # from the homepage "Campus Events & News"
    "rojgar": ("05", "Apr", "Rojgar Mela 2025", "More than 25 companies came to campus for on-the-spot interviews and job offers for all final-year trades.", "image/Events/05.jpeg"),
    "megafair": ("12", "Aug", "Mega Job Fair 2026", "More than 20 companies came to campus for on-the-spot interviews for all final-year trades.", "image/Events/00.jpeg"),
    "safety": ("22", "Sep", "Industrial Safety Workshop", "A guest lecture and hands-on workshop on modern industrial safety standards and first aid.", "image/Events/01.jpg"),
    "orientation": ("05", "Oct", "New Batch Orientation", "Welcoming the 2026 batch: introduction to the faculty, syllabus and institute guidelines.", "image/Events/02.jpg"),
    "yoga": ("21", "Jun", "International Yoga Day", "Yoga sessions, wellness activities and awareness about health and mindfulness on International Yoga Day 2026.", "image/Events/07.jpeg"),
    "tab24": ("18", "Aug", "Tablet Distribution 2024", "Government-issued tablets distributed to students to promote digital education.", "image/Events/08.jpeg"),
    "tab25": ("28", "Jul", "Mobile/Tablet Distribution 2025", "Government tablets distributed under the Digi Shakti scheme to promote digital education.", "image/Events/09.jpeg"),
    "health": ("14", "Jan", "Free Health Checkup Campaign", "Free medical consultations, screenings and health awareness for students.", "image/Events/10.jpeg"),
    "award": ("22", "Sep", "Academic Award Distribution", "A ceremony recognising students for outstanding academic performance and achievements.", "image/Events/11.jpeg"),
    "career": ("12", "Jul", "Career Counseling Seminar", "Guidance on career planning, higher education and professional opportunities.", "image/Events/12.jpeg"),
}
TRADES = [("fitter.html", "ITI Fitter", "2 years &middot; class 10 pass", "image/7.webp"),
          ("electrician.html", "ITI Electrician", "2 years &middot; class 10 pass", "Gallery/Internships/x6.jpg"),
          ("sewing.html", "ITI Sewing Technology", "1 year &middot; class 8 pass", "Gallery/Internships/w6.jpg"),
          ("copa.html", "ITI COPA (Computer)", "1 year &middot; via partner ITI", "Gallery/gallery2/17.jpg")]
REL = {
    "adm": ("fee.html", "Admission &amp; fees", "Eligibility, documents, how to apply", "form"),
    "why": ("WhySubhSnehITIBest.html", "Why Subh Sneh ITI", "Benefits of joining", "star"),
    "place": ("ins_placement.html", "Campus placement", "Recruiters and job fairs", "briefcase"),
    "cell": ("direct.html", "Placement cell", "Apprenticeships and internships", "users"),
    "gov": ("gov_scholarship.html", "UP Government scholarship", "Documents and dates", "cash"),
    "inst": ("ins_scholarship.html", "Institute scholarship", "Support for students in need", "star"),
    "fac": ("faculty.html", "Faculty &amp; staff", "Our instructors", "users"),
    "events": ("events.html", "Events &amp; councils", "Student life on campus", "calendar"),
    "lab": ("itlab.html", "Computer lab", "Wi-Fi, MS Office, Photoshop", "desktop"),
    "lib": ("library.html", "Library", "Free for trainees", "book"),
    "wifi": ("wifi.html", "Campus Wi-Fi", "Free, with power backup", "wifi"),
    "yoga": ("yoga.html", "Yoga classes", "Free for students", "sun"),
    "emg": ("emg.html", "Medical arrangements", "Health check-ups, first aid", "heart"),
    "gallery": ("Gallery/gallery2.html", "Photo gallery", "Campus life in pictures", "photo"),
    "fitter": ("fitter.html", "ITI Fitter", "2 years, class 10 pass", "wrench"),
    "elec": ("electrician.html", "ITI Electrician", "2 years, class 10 pass", "bolt"),
    "sew": ("sewing.html", "ITI Sewing Technology", "1 year, class 8 pass", "scissors"),
}
def rel(*keys):
    return related([REL[k] for k in keys])


def fact_cards(items):
    return '<div class="grid grid-cols-2 lg:grid-cols-4 gap-4 md:gap-6">' + "".join(f"""
        <div class="reveal reveal-d{min(i, 3)} group bg-white rounded-2xl shadow-xl p-5 border-b-4 border-red-600 hover:-translate-y-1 hover:shadow-2xl transition duration-300">
            <span class="w-12 h-12 rounded-xl bg-gradient-to-br from-blue-600 to-blue-900 text-white flex items-center justify-center mb-3 group-hover:from-red-500 group-hover:to-red-700 transition">{ic(icon)}</span>
            <p class="text-xs uppercase tracking-wider text-gray-500 mb-1">{label}</p>
            <p class="font-bold text-blue-900 text-lg leading-snug">{value}</p>
        </div>""" for i, (icon, label, value) in enumerate(items)) + "</div>"


def trade_cards():
    return '<div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">' + "".join(f"""
        <a href="{h}" class="reveal reveal-d{i} group block bg-white rounded-2xl shadow-lg hover:shadow-2xl overflow-hidden hover:-translate-y-1 transition duration-300">
            <span class="block aspect-[4/3] overflow-hidden"><img src="{img}" alt="{t} trainees at Subh Sneh ITI" loading="lazy" class="w-full h-full object-cover group-hover:scale-110 transition duration-700"></span>
            <span class="flex items-center justify-between p-5"><span><span class="block text-xl font-extrabold text-blue-900">{t}</span><span class="block text-sm text-gray-600">{d}</span></span><span class="text-red-600 group-hover:translate-x-1 transition">{ic("arrow")}</span></span>
        </a>""" for i, (h, t, d, img) in enumerate(TRADES)) + "</div>"


def icon_panel(icon, facts):
    """Right-hand hero panel for pages without a good large photo."""
    li = "".join(f'<li class="flex gap-3 items-start"><span class="mt-0.5 w-6 h-6 flex-shrink-0 rounded-full bg-green-400/20 text-green-300 flex items-center justify-center">{ic("check", "w-4 h-4")}</span><span>{f}</span></li>' for f in facts)
    return f"""
        <div class="relative max-w-md mx-auto w-full hero-in hero-in-3">
            <div class="absolute -inset-3 bg-gradient-to-tr from-red-500 to-yellow-400 rounded-3xl rotate-3 opacity-70" aria-hidden="true"></div>
            <div class="relative bg-blue-950/80 backdrop-blur border border-white/20 rounded-3xl p-8 shadow-2xl">
                <span class="w-24 h-24 rounded-3xl bg-gradient-to-br from-yellow-300 to-red-500 text-blue-950 flex items-center justify-center mb-6 shadow-xl animate-float">{ic(icon, "w-12 h-12")}</span>
                <ul class="space-y-3 text-lg text-blue-50">{li}</ul>
            </div>
        </div>"""


def hero_panel(word, crumbs, eb, h1, lead, icon, facts, badges=(), overlap=False, lang="en", form=None):
    """Hero with the icon panel instead of a photo."""
    h = hero(word, crumbs, eb, h1, lead, badges=badges, overlap=overlap, lang=lang, form=form)
    # turn the single-column hero into two columns and append the panel
    h = h.replace(" max-w-3xl\">", " grid lg:grid-cols-2 gap-12 items-center\">", 1)
    i = h.rindex("    </div>\n    <svg")
    return h[:i] + icon_panel(icon, facts) + "\n" + h[i:]


def note(text, icon="bulb", color="blue"):
    return (f'<div class="reveal flex gap-4 items-start bg-{color}-50 border border-{color}-100 rounded-2xl p-5 md:p-6">'
            f'<span class="w-11 h-11 flex-shrink-0 rounded-xl bg-{color}-600 text-white flex items-center justify-center">{ic(icon)}</span>'
            f'<p class="text-gray-800 text-lg leading-relaxed">{text}</p></div>')


def button(href, label, icon="arrow", primary=True, external=False):
    ext = ' target="_blank" rel="noopener"' if external else ""
    cls = ("bg-blue-800 text-white hover:bg-blue-900" if primary else "bg-white text-blue-900 border-2 border-blue-200 hover:border-blue-400")
    return f'<a href="{href}"{ext} class="inline-flex items-center gap-2 font-bold px-5 py-3 rounded-xl shadow {cls} hover:-translate-y-0.5 transition">{ic(icon, "w-5 h-5")}{label}</a>'


PAGES = {}

# ------------------------------------------------------------------ Why Subh Sneh ITI
PAGES["WhySubhSnehITIBest.html"] = dict(
    title="Why Choose Subh Sneh ITI | Private ITI in Govind Nagar, Kanpur",
    desc="Why students choose Subh Sneh Private ITI in Kanpur: NCVT-recognised trades, a placement cell, apprenticeships, scholarships, student councils and campus facilities.",
    crumbs=[HOME, CR_ABOUT, ("Why Subh Sneh ITI", None)],
    body=lambda: hero("Why Subh Sneh ITI", [HOME, CR_ABOUT], "Private ITI in Govind Nagar, Kanpur",
                      'Why choose <span class="text-gradient">Subh Sneh ITI</span>?',
                      "A recognised private ITI offering Fitter, Electrician and Sewing Technology, with a placement cell, apprenticeship support, scholarships and an active campus life.",
                      img=("image/og-image.jpg", "Subh Sneh Private ITI building in Govind Nagar, Kanpur", 1200, 630), overlap=True,
                      badges=[ic("badge", "w-4 h-4 text-yellow-300") + "NCVT code PU09002115", ic("form", "w-4 h-4 text-yellow-300") + "SCVT code 2728"],
                      floats=[("users", "1350+", "Students placed"), ("star", "15+", "Instructors")])
    + overlap(stats([("4+", "Popular courses"), ("15+", "Instructors"), ("1350+", "Students placed"), ("1500+", "Happy students")]))
    + section(heading("Benefits", "Benefits of joining Subh Sneh ITI") + cards([
        ("cap", "Strong academics", "Theory and practical training in recognised trades, taught by experienced instructors."),
        ("briefcase", "Placement &amp; job offers", "A placement cell under the Principal, campus interviews and job fairs such as Rojgar Mela 2025."),
        ("badge", "Apprenticeship offers", "Apprenticeship opportunities with industry after you finish your course."),
        ("users", "Councils &amp; forums", "Training &amp; Placement Cell, Sports, Cultural, Management, Hobby, Photography &amp; Fine Arts and Social Media &amp; Awareness councils."),
        ("desktop", "Amenities &amp; smart classes", "A computer lab with free Wi-Fi, a library, projector-based classes and power backup."),
        ("calendar", "Workshops, seminars &amp; visits", "Regular workshops and seminars, and visits to companies."),
        ("star", "Fests &amp; camps", "Annual fest, sports fest, yoga fest and awareness camps."),
        ("cash", "Scholarships", "The UP Government scholarship and the institute&rsquo;s own scholarship for students in need."),
      ], cols="sm:grid-cols-2 lg:grid-cols-4"))
    + section(heading("Trades", "Choose your trade") + trade_cards(), bg="white")
    + section(heading("Leadership", "Messages from our leadership") + quotes([
        ("Our mission at Subh Sneh I.T.I. is to empower the youth with practical, industry-ready skills. We bridge the gap between education and employment, ensuring every trainee secures a bright future.", "Sneh Sachan", "Principal", "image/Faces/Sneh.avif"),
        ("Discipline, dedication, and top-class facilities define our campus. We are proud of our 100% placement assistance record and our state-of-the-art technical laboratories.", "Raj Kumar Sachan", "Manager", "image/Faces/Raj.avif")]))
    + section(img_text("image/PPTImg/p06.webp", "Benefits to join Subh Sneh ITI: academics, apprenticeships, placements, councils, amenities, workshops and fests",
        eyebrow("Admission at a glance") + '<h2 class="text-3xl md:text-4xl font-extrabold text-gray-900 mb-6">Who can join</h2>'
        + checks(["Fitter and Electrician: class 10 pass with Science.", "Sewing Technology: class 8 pass.", "Maximum age: about 35 years.",
                  "COPA: class 10 pass (through a partner ITI).", "All trades are open to girls and boys.", "Admission 2027-28: June 2027 to 28 August 2027.",
                  "Apply online through UP SCVT (ITI code 2728), or offline for management seats."])
        + f'<div class="mt-8 flex flex-wrap gap-3">{button("fee.html", "Full admission process", "form")}</div>', 1439, 827), bg="white")
    + section(heading("Reviews", "Read what students and parents say", sub="Independent reviews of Subh Sneh ITI on Google, Justdial and Sulekha.")
              + f'<div class="flex flex-wrap justify-center gap-3">{button(GOOGLE_REVIEW_URL, "Google reviews", "star", external=True)}{button(JUSTDIAL, "Justdial reviews", "star", primary=False, external=True)}{button(SULEKHA, "Sulekha reviews", "star", primary=False, external=True)}</div>', narrow=True)
    + logos_strip(site)
    + cta("Join Subh Sneh ITI this session")
    + rel("about", "adm", "place", "reviews", "fac", "downloads"),
)

# ------------------------------------------------------------------ Admission & fees
ADM_FAQ = [
    ("When is ITI admission 2027 at Subh Sneh ITI?", "Admissions for the 2027-28 session run from June 2027 to 28 August 2027. Visit us Monday to Saturday, 10:00 AM to 5:30 PM, or call 8840315353."),
    ("How many seats are there in each trade?", "For 2026-27: Fitter 60 seats, Electrician 40 and Sewing Technology 40. COPA is offered through a partner ITI; our own COPA seats are coming soon."),
    ("Can girls take admission at Subh Sneh ITI?", "Yes. All trades, Fitter, Electrician, Sewing Technology and COPA, are open to girls and boys."),
    ("Who can apply for ITI at Subh Sneh ITI?", "For Fitter and Electrician you need to have passed class 10 with Science. For Sewing Technology you need to have passed class 8. For COPA (offered through a partner ITI) you need to have passed class 10."),
    ("Is there an age limit?", "The maximum age is about 35 years."),
    ("Which documents do I need?", "Aadhaar card, your class 10 marksheet (class 8 for Sewing Technology) and 4 passport-size photos."),
    ("How do I apply online?", "Register on the UP SCVT portal, choose Subh Sneh ITI (ITI code 2728) and your trade. Seats are allotted on merit, based on your class 10 score. After allotment, bring your documents to the institute for verification."),
    ("What is the fee at Subh Sneh ITI?", "The tuition fee is decided by NCVT/DGT and the government every year. Call 8840315353 or 7668045002 for this session&rsquo;s fee. With the UP Government scholarship, approximately the whole tuition fee is reimbursed as per government rules."),
    ("Can I get a scholarship?", "Yes. The UP Government scholarship is open to students of all categories, with registration from around 1 July. The institute also has its own scholarship for students in need."),
]
PAGES["fee.html"] = dict(
    title="ITI Admission 2027 &amp; Fees in Kanpur | Subh Sneh Private ITI",
    desc="ITI admission 2027-28 at Subh Sneh Private ITI, Kanpur runs from June to 28 August 2027: eligibility, seats, documents, online SCVT admission (ITI code 2728), management seats and fees.",
    crumbs=[HOME, CR_ADM, ("Admission &amp; fees", None)],
    schema=[faq_schema(ADM_FAQ)],
    body=lambda: hero("Admission &amp; fees", [HOME, CR_ADM], "Subh Sneh ITI, Govind Nagar",
                      'ITI <span class="text-gradient">Admission</span> &amp; Fees in Kanpur',
                      "Who can apply, the documents you need, the online SCVT route and the offline management-seat route, plus fees, scholarships and online fee payment.",
                      img=("image/10.avif", "Trainees in class at Subh Sneh ITI", 1280, 719), overlap=True,
                      badges=['<span class="w-2 h-2 rounded-full bg-green-400 animate-pulse"></span>Admission 2027-28: June &ndash; 28 Aug', ic("users", "w-4 h-4 text-yellow-300") + "Open to girls &amp; boys"],
                      floats=[("cap", "10th / 8th pass", "Eligibility"), ("form", "ITI code 2728", "UP SCVT online")])
    + overlap(fact_cards([("wrench", "Fitter", "Class 10 pass (Science) &middot; 2 years"), ("bolt", "Electrician", "Class 10 pass (Science) &middot; 2 years"),
                          ("scissors", "Sewing Technology", "Class 8 pass &middot; 1 year"), ("user", "Age limit", "Up to about 35 years")]))
    + (section(seat_cards(SEATS), pad="pt-16 md:pt-20 pb-4") if SEATS else "")
    + section(note("<strong>Admission 2027-28:</strong> June 2027 to 28 August 2027. All trades are open to girls and boys. Office hours: Monday to Saturday, 10:00 AM &ndash; 5:30 PM.", "calendar"), narrow=True, pad="py-10 md:py-12")
    + section(heading("How to apply", "Two ways to get admission") + f"""
        <div class="grid lg:grid-cols-2 gap-10">
            <div><div class="reveal flex items-center gap-3 mb-5"><span class="w-12 h-12 rounded-xl bg-blue-800 text-white flex items-center justify-center">{ic("desktop")}</span><div><h3 class="text-2xl font-extrabold text-gray-900">Online: UP SCVT merit</h3><p class="text-gray-600">Based on your class 10 score</p></div></div>
            {steps([("Register on the UP SCVT portal", f'Fill in your basic details, choose <strong>Subh Sneh ITI (ITI code 2728)</strong> and your trade, for example Fitter. <a href="{SCVT}" target="_blank" rel="noopener" class="text-blue-700 font-semibold underline">Open the SCVT portal</a>'),
                    ("Wait for the merit list", "Seats are allotted on merit."), ("Check your allotment result", ""),
                    ("Get your trade and institute", "Based on your rank."), ("Submit your documents", "Bring them to the institute for physical verification."),
                    ("We complete the rest", "The institute processes SCVT registration, NCVT verification and data migration.")])}</div>
            <div><div class="reveal flex items-center gap-3 mb-5"><span class="w-12 h-12 rounded-xl bg-red-600 text-white flex items-center justify-center">{ic("building")}</span><div><h3 class="text-2xl font-extrabold text-gray-900">Offline: management seats</h3><p class="text-gray-600">Apply directly at the institute</p></div></div>
            {steps([("Keep your documents ready", "Aadhaar card, class 10 (or class 8) marksheet and 4 passport-size photos."),
                    ("Visit the institute", ADDRESS + "."), ("Get the admission form", "From the Principal&rsquo;s office."),
                    ("Fill in and submit the form", ""), ("We complete the rest", "The institute processes SCVT registration, NCVT verification and data migration.")])}</div>
        </div>""")
    + section(heading("Documents", "Documents you need") + chips(["Aadhaar card", "Class 10 marksheet (class 8 for Sewing Technology)", "4 passport-size photos"], "form")
              + '<div class="mt-12">' + heading("Fitness", "Medical fitness", center=False) + checks([
                  "You should be physically and mentally fit for training and meet the physical standards set by the directorate of technical education.",
                  "Every admitted trainee has a medical check-up by the prescribed doctor after the session starts. If found unfit, the admission is cancelled."], "blue") + "</div>", bg="white")
    + section(heading("Fees", "Fees and scholarships", dark=True) + f"""
        <div class="grid md:grid-cols-2 gap-6">
            <div class="reveal bg-white/10 border border-white/20 backdrop-blur rounded-2xl p-7"><span class="w-12 h-12 rounded-xl bg-yellow-300 text-blue-950 flex items-center justify-center mb-4">{ic("cash")}</span>
                <h3 class="text-2xl font-extrabold mb-2">Tuition fee</h3><p class="text-blue-100 text-lg">Decided by NCVT/DGT and the government every year. Call <a href="tel:+918840315353" class="text-yellow-300 font-bold">8840315353</a> or <a href="tel:+917668045002" class="text-yellow-300 font-bold">7668045002</a> for this session&rsquo;s fee.</p></div>
            <div class="reveal reveal-d1 bg-white/10 border border-white/20 backdrop-blur rounded-2xl p-7"><span class="w-12 h-12 rounded-xl bg-yellow-300 text-blue-950 flex items-center justify-center mb-4">{ic("star")}</span>
                <h3 class="text-2xl font-extrabold mb-2">Scholarships</h3><p class="text-blue-100 text-lg mb-4">With the UP Government scholarship, approximately the whole tuition fee is reimbursed as per government rules. The institute also supports students in need.</p>
                <div class="flex flex-wrap gap-3"><a href="gov_scholarship.html" class="inline-flex items-center gap-2 bg-yellow-300 text-blue-950 font-bold px-4 py-2.5 rounded-xl hover:-translate-y-0.5 transition">UP scholarship {ic("arrow", "w-4 h-4")}</a><a href="ins_scholarship.html" class="inline-flex items-center gap-2 border border-white/50 font-bold px-4 py-2.5 rounded-xl hover:bg-white/10 transition">Institute scholarship {ic("arrow", "w-4 h-4")}</a></div></div>
        </div>""", bg="dark")
    + section('<div id="pay" class="relative -top-28" aria-hidden="true"></div>' + heading("Pay online", "Fee payment for current trainees", sub="Pay by UPI QR code or UPI ID, then send the payment for verification.") + related([
        ("Exam_Fee_Payment_Portal_1.html", "CBT &amp; practical exam fee", "1st-year trainees", "cash"),
        ("Exam_Fee_Payment_Portal_2.html", "CBT &amp; practical exam fee", "2nd-year trainees", "cash"),
        ("final_board_exam_fee_2026_payment_portal.html", "Final board form fee 2026", "Final-year trainees", "cash")], title="").replace('<h2 class="text-2xl md:text-3xl font-extrabold text-gray-900 mb-6 reveal"></h2>', "").replace('class="container mx-auto px-4 pb-16 md:pb-24"', 'class=""'))
    + section(heading("Questions", "Admission FAQ") + faq(ADM_FAQ), bg="white", narrow=True)
    + cta("Start your admission today")
    + rel("downloads", "govt", "gov", "fitter", "elec", "sew"),
)

# ------------------------------------------------------------------ Campus placement
PLACE_FAQ = [
    ("Which ITI in Kanpur has the best placement?", "Ask every ITI for its year-wise placement list with company names, and check its job fair record. At Subh Sneh ITI, 1350+ students have been placed, Rojgar Mela 2025 brought more than 25 companies to campus, and recruiters include Tata Motors, Maruti Suzuki and Hero MotoCorp."),
    ("Does Subh Sneh ITI help with placement?", "Yes. A placement cell under the Principal arranges campus interviews and job fairs. Rojgar Mela 2025 brought more than 25 companies to campus and Mega Job Fair 2026 more than 20."),
    ("Which companies have hired Subh Sneh ITI trainees?", "Our recruiters include Tata Motors, Maruti Suzuki, Hero MotoCorp, L&amp;T, Bajaj, Honda, TVS and Yazaki, as well as companies in Aurangabad, Manesar, Pune, Noida and around Kanpur."),
    ("Can I do an apprenticeship after ITI?", f"Yes. An apprenticeship is paid on-the-job training with a company after ITI. You can apply on the government apprenticeship portal, apprenticeshipindia.gov.in, and the placement cell supports applications."),
]
OUTSIDE = ["Maruti Suzuki", "UTI Suzuki, Jaipur", "Aurangabad Auto Ancillary Pvt. Ltd., Waluj", "Dhoot Transmission Pvt. Ltd., Aurangabad", "Gabriel India Ltd., Manesar",
           "Aurangabad Electrical Ltd.", "Mahindra CIE Ltd., Aurangabad", "Rucha Engineering, Maharashtra", "MNC company, Manesar (Haryana)", "Pacific Cyber Technology, Daman",
           "Chloride Metals, Pune", "Motherson, Noida", "Fiem Industries, Tapkhera", "Microturner, Baddi"]
LOCAL = ["Dada Nagar", "Fazalganj", "Kanpur University", "Pandu Nagar", "IIT Kanpur", "Burly Institute of Global Education &amp; Research, Kanpur",
         "Ambey Recruitment Services, Ghaziabad", "Glan Management Consultancy, Ghaziabad"]
PAGES["ins_placement.html"] = dict(
    title="ITI Campus Placement in Kanpur | Subh Sneh Private ITI",
    desc="Campus placement at Subh Sneh Private ITI, Kanpur: recruiters, job fairs like Rojgar Mela 2025 and Mega Job Fair 2026, companies that hired our trainees, and apprenticeships.",
    crumbs=[HOME, CR_PLACE, ("Campus placement", None)],
    schema=[faq_schema(PLACE_FAQ)],
    body=lambda: hero("Campus placement", [HOME, CR_PLACE], "Placements",
                      'ITI <span class="text-gradient">Campus Placement</span> in Kanpur',
                      "Our placement cell, campus interviews and job fairs connect Fitter, Electrician and Sewing Technology trainees with employers across India.",
                      img=("image/2.webp", "Subh Sneh ITI trainees with company representatives at a placement event", 1440, 1080), overlap=True,
                      floats=[("users", "1350+", "Students placed"), ("building", "25+ companies", "Rojgar Mela 2025")])
    + overlap(stats([("1350+", "Students placed"), ("25+", "Companies at Rojgar Mela 2025"), ("20+", "Companies at Mega Job Fair 2026"), ("56", "Jobs in one campus drive")]))
    + placement_summary()
    + logos_strip(site, "Our recruiters")
    + section(heading("Job fairs", "Placement drives on campus") + events([EVENTS["rojgar"], EVENTS["megafair"], EVENTS["career"]]))
    + section(heading("Employers", "Companies that have hired our trainees") + f"""
        <div class="grid lg:grid-cols-2 gap-10">
            <div class="reveal"><h3 class="flex items-center gap-2 text-xl font-extrabold text-blue-900 mb-4">{ic("building")}Across India</h3>{chips(OUTSIDE, "building", "blue").replace("md:grid-cols-3", "md:grid-cols-2")}</div>
            <div class="reveal reveal-d2"><h3 class="flex items-center gap-2 text-xl font-extrabold text-red-700 mb-4">{ic("pin")}In and around Kanpur</h3>{chips(LOCAL, "pin", "red").replace("md:grid-cols-3", "md:grid-cols-2")}</div>
        </div>""", bg="white")
    + section(img_text("image/PPTImg/p17.webp", "Newspaper clippings about placements and events at Subh Sneh ITI, including 56 trainees getting jobs in a campus placement",
        eyebrow("In the news") + '<h2 class="text-3xl md:text-4xl font-extrabold text-gray-900 mb-5">Our placements in the newspapers</h2>'
        + '<p class="text-lg text-gray-700 mb-6">Local newspapers have covered our campus placements and events, including a campus drive in which 56 trainees got jobs.</p>'
        + f'<div class="flex flex-wrap gap-3">{button(DRIVE_PLACED, "Placed trainees list", "download", external=True)}{button("direct.html", "Placement cell", "users", primary=False)}</div>', 1439, 827))
    + section(heading("Apprenticeship", "Apprenticeships after ITI") + note(
        f'An apprenticeship is paid, on-the-job training with a company after ITI. Apply on the government portal, <a href="{APPRENTICE}" target="_blank" rel="noopener" class="text-blue-700 font-bold underline">apprenticeshipindia.gov.in</a>. Our placement cell supports apprenticeship applications.', "badge"), bg="white", narrow=True)
    + section(heading("Questions", "Placement FAQ") + faq(PLACE_FAQ), narrow=True)
    + cta("Start a career with a job in hand")
    + rel("cell", "record", "reviews", "career", "fitter", "elec") + DATA_JS,
)

# ------------------------------------------------------------------ Placement cell
PAGES["direct.html"] = dict(
    crumbs=[HOME, CR_PLACE, ("Placement cell", None)],
    body=lambda: hero("Placement cell", [HOME, CR_PLACE], "Jobs, internships &amp; apprenticeships",
                      'Our <span class="text-gradient">Placement Cell</span>',
                      "Run under the direct control of the Principal and supervised by our Training and Placement Officer-cum-Group Instructor, the placement cell stays in constant contact with industry.",
                      img=("image/5.webp", "Subh Sneh ITI trainees in uniform", 896, 680),
                      floats=[("briefcase", "Placement cell", "Under the Principal"), ("trend", "100%", "Placement goal")])
    + section(heading("How we help", "What the placement cell does") + cards([
        ("users", "Campus interviews", "Companies interview trainees on campus. Fitter and Electrician trainees have been selected by government and private factories."),
        ("calendar", "Job fairs", "Rojgar Mela 2025 and Mega Job Fair 2026 brought more than 20&ndash;25 companies to campus."),
        ("badge", "Apprenticeships", "We help trainees apply for apprenticeships with factories after the course."),
        ("building", "Industry contact", "Constant contact with industry for better placement of trainees."),
        ("cap", "Career counselling", "Seminars on career planning, higher education and professional opportunities."),
        ("trend", "100% placement goal", "The institute aims for 100% placement."),
      ]))
    + section(heading("Focus areas", "What our Training &amp; Placement Cell covers") + chips(["Government apprenticeships", "Private apprenticeships", "On-campus placements", "Off-campus placements", "Training and hands-on workshops", "Career counselling"], "briefcase"), bg="white")
    + section(note("In August 2016, apprenticeship forms were applied for 100% of our Sewing Technology pass-outs with factories such as O.F.C. Factory and BHEL Haridwar, and with units in Nagpur, Ghaziabad and Faridabad.", "star", "yellow"), bg="white", narrow=True, pad="py-12 md:py-16")
    + section(heading("Practical exposure", "Internships &amp; industrial visits") + photos([
        ("Gallery/Internships/x2.jpg", "Practical training"), ("Gallery/Internships/i10.jpg", "On-the-job learning"),
        ("Gallery/visit/v10.jpg", "Industrial visit"), ("Gallery/visit/v20.jpg", "Industrial visit")])
        + f'<div class="mt-8 flex flex-wrap gap-3 justify-center">{button("Gallery/intern.html", "Internship photos", "photo")}{button("Gallery/visit.html", "Industrial visit photos", "photo", primary=False)}</div>')
    + section(heading("Apprenticeship", "What is an apprenticeship?") + checks([
        "A paid, long-term training programme with classroom and on-the-job training for skilled jobs.",
        "Unlike most internships, apprentices are paid, and the pay increases as you complete parts of the programme.",
        f'Apply on the government portal: <a href="{APPRENTICE}" target="_blank" rel="noopener" class="text-blue-700 font-bold underline">apprenticeshipindia.gov.in</a>.'], "blue"), bg="white", narrow=True)
    + cta("Talk to our placement cell")
    + rel("place", "appr", "fitter", "elec", "sew", "adm"),
)

# ------------------------------------------------------------------ Faculty
PAGES["faculty.html"] = dict(
    crumbs=[HOME, CR_ABOUT, ("Faculty &amp; staff", None)],
    body=lambda: hero("Faculty &amp; staff", [HOME, CR_ABOUT], "Our team",
                      'Faculty &amp; <span class="text-gradient">Staff</span>',
                      "Experienced instructors with practical and theoretical knowledge, who prepare trainees for industry and help them build confidence.",
                      img=("image/6.webp", "Classroom session at Subh Sneh ITI", 722, 541),
                      floats=[("users", "15+", "Instructors")])
    + section(heading("Leadership", "Messages from our leadership") + quotes([
        ("Our mission at Subh Sneh I.T.I. is to empower the youth with practical, industry-ready skills. We bridge the gap between education and employment, ensuring every trainee secures a bright future.", "Sneh Sachan", "Principal", "image/Faces/Sneh.avif"),
        ("Discipline, dedication, and top-class facilities define our campus. We are proud of our 100% placement assistance record and our state-of-the-art technical laboratories.", "Raj Kumar Sachan", "Manager", "image/Faces/Raj.avif")]))
    + faculty_section()
    + section(heading("Teaching", "What our instructors bring") + cards([
        ("star", "Highly experienced", "Every instructor at Subh Sneh ITI is highly experienced."),
        ("wrench", "Practical and theory", "Instructors have both practical and theoretical knowledge of their trade."),
        ("chat", "Clear communication", "Good subject knowledge and communication."),
        ("users", "Friendly and collaborative", "A friendly attitude and a focus on working together."),
        ("shield", "Ethics and discipline", "A strong focus on ethics and discipline in class and in the workshop."),
        ("trend", "Confidence and personality", "Teachers build students&rsquo; confidence and develop their personality."),
        ("building", "Ready for industry", "Good-quality training that prepares trainees for industry."),
        ("briefcase", "Placement support", "Our Training and Placement Officer-cum-Group Instructor supervises the placement cell."),
      ], cols="sm:grid-cols-2 lg:grid-cols-4"), bg="white")
    + section(heading("In class", "Learning at Subh Sneh ITI") + photos([
        ("Gallery/Internships/i8.jpg", "Classroom session"), ("Gallery/gallery1/15.jpg", "Workshop training"),
        ("Gallery/Internships/i13.jpg", "Electrical training"), ("Gallery/Internships/w3.jpg", "Bench work")]))
    + cta("Learn from experienced instructors")
    + rel("why", "about", "fitter", "elec", "sew", "adm") + DATA_JS,
)

# ------------------------------------------------------------------ UP Government scholarship
GOV_FAQ = [
    ("Who can get the UP scholarship for ITI?", "Scholarships are available for students of all categories (castes) at Subh Sneh ITI."),
    ("When does scholarship registration open?", "Registration usually opens from around 1 July."),
    ("How much scholarship do ITI students get?", "As per government rules, approximately the whole tuition fee is reimbursed as scholarship."),
    ("Which documents are needed for the UP scholarship?", "Income certificate (latest, for the admission year), online caste certificate, Aadhaar card, admission registration number, admission fee slip, passport-size photo, high school certificate and bank account details."),
    ("Where do I apply?", f"On the official UP Government scholarship portal, scholarship.up.gov.in."),
]
PAGES["gov_scholarship.html"] = dict(
    crumbs=[HOME, CR_SCH, ("UP Government scholarship", None)],
    schema=[faq_schema(GOV_FAQ)],
    body=lambda: hero_panel("UP Government scholarship", [HOME, CR_SCH], "Scholarship",
                            'UP Government <span class="text-gradient">Scholarship</span> for ITI Students',
                            "Students of all categories at Subh Sneh ITI can apply for the UP Government scholarship and fee reimbursement. As per government rules, approximately the whole tuition fee is reimbursed.",
                            "cash", ["Open to students of all categories", "Registration from around 1 July", "Approx. whole tuition fee reimbursed"])
    + section(heading("Documents", "Documents you need") + chips([
        "Income certificate (latest, admission year)", "Online caste certificate", "Aadhaar card", "Admission registration number",
        "Admission fee slip", "Passport-size photograph", "High school certificate", "Bank account details"], "form"))
    + section(heading("How to apply", "How to apply") + steps([
        ("Take admission at Subh Sneh ITI", "Your admission registration number and fee slip come from the institute."),
        ("Keep your documents ready", "See the list above."),
        ("Apply on the official portal", f'Registration usually opens from around 1 July on <a href="{UP_SCHOLARSHIP}" target="_blank" rel="noopener" class="text-blue-700 font-bold underline">scholarship.up.gov.in</a>.')])
        + f'<div class="reveal mt-10"><img src="image/upScholarship.webp" alt="UP scholarship and fee reimbursement online system" width="1444" height="313" loading="lazy" class="w-full h-auto rounded-2xl shadow-lg"></div>'
        + f'<div class="mt-8 flex flex-wrap gap-3">{button(UP_SCHOLARSHIP, "Official scholarship portal", "arrow", external=True)}{button("ins_scholarship.html", "Institute scholarship", "star", primary=False)}</div>', bg="white", narrow=True)
    + section(heading("Questions", "Scholarship FAQ") + faq(GOV_FAQ), narrow=True)
    + cta("Study at Subh Sneh ITI with a scholarship")
    + rel("inst", "downloads", "adm", "fitter", "elec", "why"),
)

# ------------------------------------------------------------------ Institute scholarship
PAGES["ins_scholarship.html"] = dict(
    crumbs=[HOME, CR_SCH, ("Institute scholarship", None)],
    body=lambda: hero("Institute scholarship", [HOME, CR_SCH], "Scholarship",
                      'Institute <span class="text-gradient">Scholarship</span>',
                      "Subh Sneh ITI gives financial aid to bright students who want to learn but are weak financially.",
                      img=("image/Events/11.jpeg", "Academic award distribution at Subh Sneh ITI", 1244, 713),
                      floats=[("star", "Merit + need", "Based on both")])
    + section(heading("Eligibility", "Who can apply") + cards([
        ("calendar", "Good attendance", ""), ("cap", "Good academic score", ""), ("form", "Income certificate", "Proof of family income."),
        ("users", "Affidavit from parents", ""), ("user", "Passport-size photograph", "")], cols="sm:grid-cols-2 lg:grid-cols-5"))
    + section(note('You can also apply for the <a href="gov_scholarship.html" class="text-blue-700 font-bold underline">UP Government scholarship</a>, which reimburses approximately the whole tuition fee as per government rules.', "cash"), bg="white", narrow=True, pad="py-12 md:py-16")
    + cta("Ask us about the institute scholarship")
    + rel("gov", "adm", "why", "fitter", "elec", "sew"),
)

# ------------------------------------------------------------------ Facilities
PAGES["itlab.html"] = dict(
    crumbs=[HOME, CR_FAC, ("Computer lab", None)],
    body=lambda: hero_panel("Computer lab", [HOME, CR_FAC], "Facilities", 'Computer <span class="text-gradient">Lab</span>',
                            "A computer lab with free Wi-Fi and power backup, where trainees learn MS Office, Excel, PowerPoint and Photoshop alongside their trade.",
                            "desktop", ["Free 24-hour Wi-Fi", "Power backup", "Projector-based classes"])
    + section(heading("Software", "What you learn") + cards([("form", "MS Office", ""), ("trend", "MS Excel", ""), ("desktop", "MS PowerPoint", ""), ("photo", "Photoshop", "")], cols="grid-cols-2 lg:grid-cols-4"))
    + section(heading("Facilities", "In the lab") + chips(["Free 24-hour Wi-Fi", "Power backup", "Computer skill-based classes", "Whiteboard teaching", "Projector-based classes",
                                                          "Backup accessories", "Free workshop materials", "Water cooler", "Placement guidance", "Personality development classes"], "check"), bg="white")
    + cta("See the computer lab in person")
    + rel("wifi", "lib", "yoga", "fitter", "elec", "sew"),
)
PAGES["library.html"] = dict(
    crumbs=[HOME, CR_FAC, ("Library", None)],
    body=lambda: hero_panel("Library", [HOME, CR_FAC], "Facilities", 'Our <span class="text-gradient">Library</span>',
                            "A free library for trainees, teachers and faculty, with books that cover the syllabus and books for careers, computers and inspiration.",
                            "book", ["Free for trainees and faculty", "Books covering the syllabus", "Quiet, comfortable space"])
    + section(heading("Inside", "What you will find") + cards([
        ("book", "Syllabus books", "Books that cover the ITI syllabus."), ("trend", "Career building", "Books for building your future and career."),
        ("desktop", "Computer books", "Books on computer specialisation."), ("star", "Inspiration", "Books based on the thoughts of inspiring people."),
        ("users", "Room to study", "Enough space for trainees; quiet and comfortable."), ("cash", "Free of cost", "Free for Subh Sneh ITI trainees, teachers and faculty.")]))
    + cta("Visit our library")
    + rel("lab", "wifi", "yoga", "fitter", "elec", "sew"),
)
PAGES["wifi.html"] = dict(
    crumbs=[HOME, CR_FAC, ("Campus Wi-Fi", None)],
    body=lambda: hero_panel("Campus Wi-Fi", [HOME, CR_FAC], "Facilities", 'Campus <span class="text-gradient">Wi-Fi</span>',
                            "Free high-speed Wi-Fi with power backup, open to all students and faculty.",
                            "wifi", ["Free for students and faculty", "Available 24 hours", "Power backup"])
    + section(heading("Wi-Fi", "Always connected") + cards([
        ("wifi", "Free of cost", "All students and faculty can use the high-speed Wi-Fi for free."), ("clock", "24-hour access", "The Wi-Fi is available round the clock."),
        ("bolt", "Power backup", "Backup power keeps the network running."), ("desktop", "In the computer lab", "Free Wi-Fi supports classes in the computer lab.")], cols="sm:grid-cols-2 lg:grid-cols-4"))
    + cta("Come and see our campus")
    + rel("lab", "lib", "yoga", "fitter", "elec", "sew"),
)
PAGES["yoga.html"] = dict(
    crumbs=[HOME, CR_FAC, ("Yoga classes", None)],
    body=lambda: hero("Yoga classes", [HOME, CR_FAC], "Facilities", 'Free <span class="text-gradient">Yoga</span> Classes',
                      "Free yoga classes for all students and faculty: a disciplined way to reach your goals and control body and mind.",
                      img=("Gallery/gallery2/27.jpeg", "Students in a yoga session at Subh Sneh ITI", 1280, 960),
                      floats=[("sun", "Free", "For students and faculty"), ("calendar", "21 June", "International Yoga Day")])
    + section(heading("Why yoga", "Why we practise yoga") + checks([
        "A disciplined method for reaching your goals.", "Techniques to control the body and the mind.",
        "Yoga is a set of physical, mental and spiritual practices that began in ancient India.",
        "Free for all Subh Sneh ITI students and faculty."]), narrow=True)
    + section(heading("Events", "Yoga on campus") + events([EVENTS["yoga"]]).replace("grid sm:grid-cols-2 lg:grid-cols-3 gap-6", "grid gap-6 max-w-md mx-auto"), bg="white")
    + section(photos([("Gallery/gallery2/21.jpeg", "Yoga session"), ("Gallery/gallery2/23.jpeg", "Meditation"), ("Gallery/gallery2/24.jpeg", "Yoga practice"), ("Gallery/gallery2/28.jpeg", "Yoga session")]), pad="py-12 md:py-16")
    + cta("Join a campus that cares about your health")
    + rel("events", "emg", "lab", "lib", "gallery", "adm"),
)
PAGES["emg.html"] = dict(
    crumbs=[HOME, CR_FAC, ("Medical arrangements", None)],
    body=lambda: hero("Medical arrangements", [HOME, CR_FAC], "Facilities", 'Emergency <span class="text-gradient">Medical</span> Arrangements',
                      "Arrangements for immediate medical care, supported by free health check-up campaigns and training in industrial safety and first aid.",
                      img=("image/Events/10.jpeg", "Free health check-up campaign at Subh Sneh ITI", 1599, 899),
                      floats=[("heart", "Free check-ups", "Health campaign"), ("shield", "First aid", "Safety workshop")])
    + section(heading("On campus", "Health and safety activities") + events([EVENTS["health"], EVENTS["safety"]]).replace("grid sm:grid-cols-2 lg:grid-cols-3 gap-6", "grid sm:grid-cols-2 gap-6 max-w-4xl mx-auto"))
    + section(note('In a medical emergency, call <a href="tel:108" class="font-extrabold text-red-700">108</a> for an ambulance or <a href="tel:112" class="font-extrabold text-red-700">112</a> for any emergency, and inform the institute office.', "phone", "red"), bg="white", narrow=True, pad="py-12 md:py-16")
    + cta("A safe campus for every trainee")
    + rel("yoga", "events", "lab", "lib", "adm", "tree"),
)
PAGES["tree.html"] = dict(
    crumbs=[HOME, CR_FAC, ("Tree plantation", None)],
    body=lambda: hero_panel("Tree plantation", [HOME, CR_FAC], "Awareness", 'Tree <span class="text-gradient">Plantation</span> Drive',
                            "Students and staff of Subh Sneh ITI take part in tree plantation as part of our awareness activities.",
                            "leaf", ["Students and staff take part", "Part of our awareness camps"])
    + section(heading("Why it matters", "Why we plant trees") + checks([
        "Trees give us oxygen and improve air quality.", "They conserve water and protect the soil.", "They support wildlife and help the climate.",
        "During photosynthesis, trees take in carbon dioxide and release the oxygen we breathe."]), narrow=True)
    + cta("Be part of an active campus")
    + rel("events", "yoga", "emg", "gallery", "why", "adm"),
)

# ------------------------------------------------------------------ Events & councils
COUNCILS = [
    ("music", "Cultural Council", "Dancing, singing, acting and theatre, mime and performances, events and programmes."),
    ("trend", "Sports Council", "Physical activities, cricket, kho kho, running, chess and treadmill."),
    ("chat", "Literary Council", "English speaking, writing and listening, group debates and fun activities."),
    ("cog", "Hobby Club", "Gadget analysis, working models, gadget making, testing and maintenance."),
    ("photo", "Photography &amp; Fine Arts Club", "Crafting, painting and arts, graphic and visual design, innovation and creation."),
    ("building", "Management Council", "Institute events, seminars, fests and award distribution events."),
    ("megaphone", "Social Media &amp; Awareness Council", "Social issues, awareness, policies, benefits and safety."),
    ("briefcase", "Training &amp; Placement Cell", 'Campus interviews, job fairs and apprenticeships. <a href="direct.html" class="text-blue-700 font-semibold underline">Learn more</a>'),
]
PAGES["events.html"] = dict(
    title="Events, Councils &amp; Student Activities | Subh Sneh ITI Kanpur",
    desc="Campus life at Subh Sneh Private ITI, Kanpur: job fairs, Yoga Day, tablet distribution, health camps, award ceremonies, and student councils and clubs.",
    crumbs=[HOME, CR_ABOUT, ("Events &amp; councils", None)],
    body=lambda: hero("Events &amp; councils", [HOME, CR_ABOUT], "Student life", 'Events &amp; <span class="text-gradient">Student Life</span>',
                      "Job fairs, workshops, festivals and student councils and clubs keep campus life at Subh Sneh ITI active.",
                      img=("image/Events/00.jpeg", "Mega Job Fair at Subh Sneh ITI", 1280, 960),
                      floats=[("calendar", "Job fairs", "Rojgar Mela and more"), ("users", "Councils", "And clubs")])
    + section(heading("Campus events", "Recent events at Subh Sneh ITI") + events([EVENTS[k] for k in ("rojgar", "megafair", "yoga", "tab25", "tab24", "health", "award", "career", "safety", "orientation")]))
    + section(heading("Councils &amp; clubs", "Council of Student Activities", sub="Every trainee can join a council or club and build skills beyond the trade.") + cards(COUNCILS, cols="sm:grid-cols-2 lg:grid-cols-4"), bg="white")
    + section(heading("Fests", "Fests, camps and visits") + chips(["Annual fest", "Sports fest", "Yoga fest", "Awareness camps", "Workshops and seminars", "Company visits"], "star"))
    + section(img_text("image/PPTImg/p16.webp", "Snippets of fests and events at Subh Sneh ITI",
        eyebrow("Highlights") + '<h2 class="text-3xl md:text-4xl font-extrabold text-gray-900 mb-5">Moments from our fests and events</h2>'
        + '<p class="text-lg text-gray-700 mb-6">From cultural programmes to award ceremonies, see more of campus life in our photo galleries.</p>'
        + f'<div class="flex flex-wrap gap-3">{button("Gallery/annual.html", "Annual function photos", "photo")}{button("Gallery/extra.html", "Activity photos", "photo", primary=False)}</div>', 1439, 827), bg="white")
    + cta("Be part of campus life at Subh Sneh ITI")
    + rel("gallery", "tree", "yoga", "place", "adm", "fac"),
)


# ------------------------------------------------------------------ Reviews
GOOGLE_REVIEW_URL = "https://share.google/NVycg4B0Rysc1iuSf"  # Google Business Profile review link (from the institute)


def platform_cards():
    items = [(GOOGLE_REVIEW_URL, "Google", "Reviews on Google"), (JUSTDIAL, "Justdial", "Subh Sneh Iti, Govind Nagar"), (SULEKHA, "Sulekha", "Subh Sneh Iti, Govind Nagar")]
    return '<div class="grid md:grid-cols-3 gap-5">' + "".join(f"""
        <a href="{u}" target="_blank" rel="noopener" class="reveal reveal-d{i} group flex items-center gap-4 bg-white rounded-2xl shadow-md hover:shadow-xl p-5 hover:-translate-y-1 transition duration-300">
            <span class="w-12 h-12 flex-shrink-0 rounded-xl bg-yellow-100 text-yellow-600 flex items-center justify-center group-hover:bg-yellow-400 group-hover:text-blue-950 transition">{ic("star")}</span>
            <span class="flex-1"><span class="block text-lg font-extrabold text-blue-900">{n} reviews</span><span class="block text-sm text-gray-600">{d}</span></span>
            <span class="text-red-600 group-hover:translate-x-1 transition">{ic("arrow")}</span>
        </a>""" for i, (u, n, d) in enumerate(items)) + "</div>"


PAGES["reviews.html"] = dict(
    title="Subh Sneh Private ITI Kanpur Reviews | Students &amp; Parents",
    desc="Read reviews of Subh Sneh Private ITI, Govind Nagar, Kanpur from students and parents on Google, Justdial and Sulekha, and share your own experience.",
    crumbs=[HOME, CR_ABOUT, ("Reviews", None)],
    body=lambda: hero_panel("Reviews", [HOME, CR_ABOUT], "What people say", 'Subh Sneh Private ITI <span class="text-gradient">Reviews</span>',
                            "What students and parents say about Subh Sneh Private ITI in Govind Nagar, Kanpur. Read independent reviews on Google, Justdial and Sulekha, or share your own.",
                            "star", ["Reviews on Google Maps", "Reviews on Justdial", "Reviews on Sulekha"])
    + section(heading("Read reviews", "Read our reviews") + platform_cards())
    + '\n<section class="bg-white py-16 md:py-24" data-csv="data/reviews.csv" data-render="reviews" hidden><div class="relative container mx-auto px-4">'
    + heading("Testimonials", "What our students and parents say") + '<div data-target class="grid md:grid-cols-2 lg:grid-cols-3 gap-6"></div></div></section>'
    + section(heading("Your turn", "Studied at Subh Sneh ITI? Share your experience")
              + note("Your review helps the next student choose the right ITI. It takes a minute on Google.", "chat")
              + f'<div class="mt-6 flex flex-wrap gap-3 justify-center">{button(GOOGLE_REVIEW_URL, "Write a Google review", "star", external=True)}{button(JUSTDIAL, "Review on Justdial", "star", primary=False, external=True)}</div>', narrow=True)
    + cta("See the campus for yourself")
    + rel("about", "why", "place", "adm", "fitter", "contact")
    + DATA_JS,
)

# ------------------------------------------------------------------ Galleries
GALLERIES = [
    ("Gallery/gallery2.html", "All photos", "Photo Gallery", "Photo Gallery | Subh Sneh Private ITI Kanpur",
     "Photos of training, workshops, events, job fairs and campus life at Subh Sneh Private ITI, Govind Nagar, Kanpur.", "Training, events, job fairs and campus life."),
    ("Gallery/gallery1.html", "Workshop &amp; campus", "Workshop &amp; Campus Photos", "Workshop &amp; Campus Photos | Subh Sneh Private ITI",
     "Photos of Fitter, Electrician and Sewing Technology trainees in the workshops, labs and campus of Subh Sneh Private ITI, Kanpur.", "Trainees at work in our workshops and labs."),
    ("Gallery/intern.html", "Internships", "Internship &amp; Practical Training", "Internship &amp; Practical Training Photos | Subh Sneh ITI",
     "Photos of Subh Sneh Private ITI trainees during internships, practical training and on-the-job learning.", "Trainees during internships and practical training."),
    ("Gallery/visit.html", "Industrial visits", "Industrial Visits", "Industrial Visits | Subh Sneh Private ITI Kanpur",
     "Photos from company and industrial visits by trainees of Subh Sneh Private ITI, Govind Nagar, Kanpur.", "Trainees visiting companies and industrial units."),
    ("Gallery/workshop.html", "Workshops &amp; seminars", "Workshops &amp; Seminars", "Workshops &amp; Seminars | Subh Sneh Private ITI Kanpur",
     "Photos of workshops, seminars and training sessions for trainees at Subh Sneh Private ITI, Kanpur.", "Workshops, seminars and training sessions."),
    ("Gallery/annual.html", "Annual function", "Annual Function", "Annual Function Photos | Subh Sneh Private ITI Kanpur",
     "Photos from the annual function and celebrations at Subh Sneh Private ITI, Govind Nagar, Kanpur.", "Celebrations, guests and awards at our annual function."),
    ("Gallery/extra.html", "Activities", "Extra-Curricular Activities", "Extra-Curricular Activities | Subh Sneh Private ITI",
     "Photos of sports, cultural and extra-curricular activities at Subh Sneh Private ITI, Govind Nagar, Kanpur.", "Sports, games and cultural activities."),
]


def gallery_images(rel_path):
    src = open(os.path.join(ROOT, rel_path), encoding="utf-8").read()
    if "data-lightbox" in src:  # already generated: read the full-size paths back
        return re.findall(r'data-full="(?:\.\./)*([^"]+)"', src)
    base = os.path.dirname(rel_path)
    out = []
    for u in re.findall(r'(?i)<img[^>]+src="([^"]+)"', src):
        if u.startswith(("http", "data:")):
            continue
        p = os.path.normpath(os.path.join(base, u))
        if os.path.exists(os.path.join(ROOT, p)) and p not in out:
            out.append(p)
    return out


def thumb(path):
    """600px JPEG thumbnail in Gallery/thumbs/ for big images; small images are used as they are."""
    full = os.path.join(ROOT, path)
    w = int(subprocess.run(["sips", "-g", "pixelWidth", full], capture_output=True, text=True).stdout.split()[-1])
    if w <= 640 and os.path.getsize(full) < 80 * 1024:
        return path
    name = "Gallery/thumbs/" + re.sub(r"[^A-Za-z0-9]+", "_", os.path.splitext(path)[0]) + ".jpg"
    out = os.path.join(ROOT, name)
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(full):
        os.makedirs(os.path.dirname(out), exist_ok=True)
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "low", "-Z", "600", full, "--out", out], capture_output=True)
    return name


def gallery_page(entry):
    rel_path, tab, h1, title, desc, lead = entry
    imgs = gallery_images(rel_path)
    tabs = "".join(
        f'<a href="{r}" class="flex-shrink-0 px-4 py-2 rounded-full font-semibold text-sm transition '
        + ("bg-red-600 text-white shadow" if r == rel_path else "bg-white text-blue-900 border border-gray-200 hover:border-blue-400") + f'">{t}</a>'
        for r, t, *_ in GALLERIES)
    items = "".join(f"""
            <button type="button" data-lightbox data-full="{p}" class="group relative block w-full mb-4 break-inside-avoid overflow-hidden rounded-2xl shadow-md hover:shadow-2xl focus:outline-none focus:ring-4 focus:ring-blue-300 transition">
                <img src="{thumb(p)}" alt="{re.sub(r"&amp;", "and", h1)} photo {i + 1} - Subh Sneh ITI Kanpur" loading="lazy" class="w-full h-auto group-hover:scale-105 transition duration-500">
                <span class="absolute inset-0 bg-gradient-to-t from-blue-950/70 via-transparent to-transparent opacity-0 group-hover:opacity-100 transition flex items-end justify-end p-3"><span class="w-10 h-10 rounded-full bg-white/90 text-blue-900 flex items-center justify-center">{ic("plus", "w-5 h-5")}</span></span>
            </button>""" for i, p in enumerate(imgs))
    body = (hero(re.sub(r"<[^>]+>", "", h1), [HOME, CR_GAL], f"{len(imgs)} photos", f'<span class="text-gradient">{h1}</span>', lead)
            + f'\n<section class="container mx-auto px-4 pt-4 md:pt-6"><nav aria-label="Photo galleries" class="flex gap-2 overflow-x-auto hide-scrollbar pb-2">{tabs}</nav></section>'
            + f'\n<section class="container mx-auto px-4 py-8 md:py-12"><div class="columns-2 md:columns-3 lg:columns-4 gap-4">{items}\n</div></section>'
            + cta("Like what you see? Visit our campus")
            + rel("events", "place", "why", "fitter", "elec", "sew"))
    return page(site, rel_path, [HOME, CR_GAL, (h1, None)], body, title=title, desc=desc, gallery=True), len(imgs)


# ------------------------------------------------------------------ data files (seats, placement record)
import csv, json as _json, math

SHOW_FULL_NAMES = True  # the institute confirmed on 2026-11-28 that trainees may be listed with full names
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
TRADE_ORDER = ["Fitter", "Electrician", "Sewing Technology", "COPA"]
TRADE_COLOR = {"Fitter": "#257de0", "Electrician": "#f47230", "Sewing Technology": "#00b894", "COPA": "#f2a600"}  # validated categorical slots 1-4


def load_csv(name, folder=None):
    path = os.path.join(folder or DATA, name)
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(fh) if any((v or "").strip() for v in r.values())]


SEATS = load_csv("seats.csv")
PUBLIC_DATA = os.path.join(ROOT, "data")  # uploaded with the site; staff can replace these CSVs on the server
PLACEMENTS = load_csv("placements.csv", PUBLIC_DATA)


def h(t):
    return (t or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def short_name(n):
    if SHOW_FULL_NAMES:
        return n
    parts = n.split()
    return parts[0] if len(parts) == 1 else f"{parts[0]} {parts[-1][0]}."


def seat_cards(seats):
    if not seats:
        return ""
    icon = {"Fitter": "wrench", "Electrician": "bolt", "Sewing Technology": "scissors", "COPA": "desktop"}
    session = seats[0].get("session", "")
    out = []
    for i, r in enumerate(seats):
        val = r.get("seats", "")
        if val.isdigit():
            big = (f'<p class="text-5xl font-extrabold text-blue-900 my-2">{h(val)}</p><p class="text-sm uppercase tracking-wider text-gray-500">seats'
                   + (f' &middot; {h(r["units"])} units' if r.get("units") else "") + "</p>")
        else:
            big = (f'<p class="text-2xl font-extrabold text-blue-900 my-3">{h(val or "Coming soon")}</p>'
                   + ('<p class="text-sm text-gray-500">Now through a partner ITI</p>' if r.get("trade") == "COPA" else ""))
        out.append(f"""
        <div class="reveal reveal-d{i % 4} bg-white rounded-2xl shadow-xl p-6 border-b-4 border-red-600 text-center hover:-translate-y-1 transition duration-300">
            <span class="mx-auto w-12 h-12 rounded-xl bg-gradient-to-br from-blue-600 to-blue-900 text-white flex items-center justify-center mb-3">{ic(icon.get(r.get("trade"), "cap"))}</span>
            <p class="font-extrabold text-gray-900 text-lg">{h(r.get("trade"))}</p>{big}
        </div>""")
    return heading("Seats", f"Seats per trade{f' ({h(session)})' if session else ''}") + f'<div class="grid grid-cols-2 lg:grid-cols-{min(len(seats), 4)} gap-4 md:gap-6">{"".join(out)}</div>'


def compare_table(head, rows, hl=None):
    """Responsive comparison table: a table on desktop, stacked cards on phones. hl = index of the highlighted column."""
    th = "".join(f'<th scope="col" class="px-5 py-4 font-extrabold {"bg-red-600" if i == hl else ""}">{c}</th>' for i, c in enumerate(head))
    trs = ""
    for row in rows:
        tds = ""
        for i, cell in enumerate(row):
            lab = re.sub(r"<[^>]+>", "", head[i])
            if i == 0:
                tds += f'<th scope="row" class="block md:table-cell px-5 pt-4 md:py-4 font-extrabold text-blue-900 align-top">{cell}</th>'
            else:
                tds += (f'<td data-label="{h(lab)}" class="block md:table-cell px-5 py-2 md:py-4 align-top text-gray-700 {"md:bg-blue-50/70 font-semibold text-gray-900" if i == hl else ""} '
                        f'before:content-[attr(data-label)] before:block before:text-xs before:uppercase before:tracking-wider before:text-gray-500 md:before:content-none">{cell}</td>')
        trs += f'<tr class="block md:table-row border-b border-gray-100 last:border-0 pb-3 md:pb-0">{tds}</tr>'
    return (f'<div class="reveal overflow-hidden rounded-2xl shadow-xl bg-white"><table class="w-full text-left">'
            f'<thead class="hidden md:table-header-group bg-blue-900 text-white"><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')


def nice_step(raw):
    p = 10 ** math.floor(math.log10(max(raw, 1)))
    for m in (1, 2, 5, 10):
        if raw <= m * p:
            return m * p
    return 10 * p


def placement_chart(rows):
    """Stacked columns: trainees placed per year, split by trade. Thin columns, 2px surface gaps,
    rounded data-ends, hairline grid, legend, totals on caps, hover/focus tooltip and a table twin."""
    years = sorted({int(r["year"]) for r in rows if r.get("year", "").isdigit()})
    trades = [t for t in TRADE_ORDER if any(r.get("trade") == t for r in rows)]
    cnt = {(y, t): sum(1 for r in rows if r.get("year") == str(y) and r.get("trade") == t) for y in years for t in trades}
    tot = {y: sum(cnt[(y, t)] for t in trades) for y in years}
    if not years:
        return ""
    step = nice_step(max(tot.values()) / 4)
    top = max(step, math.ceil(max(tot.values()) / step) * step)
    W, H, L, R, T, B = 720, 330, 46, 12, 30, 34
    pw, ph = W - L - R, H - T - B
    band = pw / len(years)
    bw = min(24, band * 0.45)
    base = T + ph
    out = [f'<svg class="pc-svg w-full h-auto" viewBox="0 0 {W} {H}" role="img" aria-label="Trainees placed each year, by trade" font-family="system-ui, -apple-system, Segoe UI, sans-serif">']
    v = 0
    while v <= top:  # hairline grid + y ticks
        y = base - v / top * ph
        out.append(f'<line x1="{L}" x2="{W - R}" y1="{y:.1f}" y2="{y:.1f}" stroke="{"#c2c2c2" if v == 0 else "#e7e7e7"}" stroke-width="1"/>')
        out.append(f'<text x="{L - 8}" y="{y + 4:.1f}" text-anchor="end" font-size="12" fill="#666666" style="font-variant-numeric:tabular-nums">{v:,}</text>')
        v += step
    for i, yr in enumerate(years):
        cx = L + band * (i + 0.5)
        x = cx - bw / 2
        parts, cum = [], 0.0
        segs = [(t, cnt[(yr, t)]) for t in trades if cnt[(yr, t)] > 0]
        g = [f'<g class="pc-col">']
        for k, (t, val) in enumerate(segs):
            hgt = val / top * ph
            y0 = base - cum - hgt
            is_top = k == len(segs) - 1
            gap = 0 if is_top else min(2, hgt / 2)  # 2px surface gap between stacked segments
            ys, hs = y0 + gap, max(hgt - gap, 0.5)
            if is_top and hs > 4:  # rounded data-end on the top segment only, square at the baseline side
                r = 4
                g.append(f'<path d="M{x:.1f},{ys + hs:.1f} V{ys + r:.1f} Q{x:.1f},{ys:.1f} {x + r:.1f},{ys:.1f} H{x + bw - r:.1f} Q{x + bw:.1f},{ys:.1f} {x + bw:.1f},{ys + r:.1f} V{ys + hs:.1f} Z" fill="{TRADE_COLOR[t]}"/>')
            else:
                g.append(f'<rect x="{x:.1f}" y="{ys:.1f}" width="{bw:.1f}" height="{hs:.1f}" fill="{TRADE_COLOR[t]}"/>')
            cum += hgt
            parts.append({"t": t, "v": val, "c": TRADE_COLOR[t]})
        g.append("</g>")
        out += g
        out.append(f'<text x="{cx:.1f}" y="{base - cum - 8:.1f}" text-anchor="middle" font-size="13" font-weight="700" fill="#191919">{tot[yr]:,}</text>')
        out.append(f'<text x="{cx:.1f}" y="{base + 22:.1f}" text-anchor="middle" font-size="12" fill="#666666">{yr}</text>')
        label = f"{yr}: {tot[yr]} placed. " + ", ".join(f"{p['t']} {p['v']}" for p in parts)
        out.append(f'<rect class="pc-hit" x="{cx - band / 2:.1f}" y="{T - 20}" width="{band:.1f}" height="{ph + 20}" fill="transparent" tabindex="0" role="button" aria-label="{h(label)}" data-b="{h(_json.dumps({"year": yr, "total": tot[yr], "parts": parts}))}"/>')
    out.append("</svg>")
    legend = "".join(f'<li class="flex items-center gap-2"><span class="w-3 h-3 rounded-sm" style="background:{TRADE_COLOR[t]}"></span>{t}</li>' for t in trades)
    table_rows = "".join(f'<tr class="border-t border-gray-100"><th scope="row" class="py-2 pr-4 font-semibold">{yr}</th>' + "".join(f'<td class="py-2 pr-4 tabular-nums">{cnt[(yr, t)]}</td>' for t in trades) + f'<td class="py-2 font-bold tabular-nums">{tot[yr]}</td></tr>' for yr in years)
    return f"""
    <div class="reveal bg-white rounded-2xl shadow-xl p-5 md:p-8">
        <div class="flex flex-wrap items-baseline justify-between gap-3 mb-4">
            <h3 class="text-xl md:text-2xl font-extrabold text-gray-900">Trainees placed each year, by trade</h3>
            <ul class="flex flex-wrap gap-x-5 gap-y-2 text-sm text-gray-700" style="font-family:system-ui,-apple-system,'Segoe UI',sans-serif">{legend}</ul>
        </div>
        <div class="pc-chart relative">{"".join(out)}<div class="pc-tip" hidden></div></div>
        <details class="mt-4 text-sm" style="font-family:system-ui,-apple-system,'Segoe UI',sans-serif"><summary class="cursor-pointer font-semibold text-blue-800">View as table</summary>
            <div class="overflow-x-auto mt-3"><table class="min-w-full text-left"><thead><tr class="text-gray-500"><th class="py-2 pr-4 font-semibold">Year</th>{"".join(f'<th class="py-2 pr-4 font-semibold">{t}</th>' for t in trades)}<th class="py-2 font-semibold">Total</th></tr></thead><tbody>{table_rows}</tbody></table></div>
        </details>
    </div>"""


def clean_placements(rows):
    out = []
    for r in rows:
        y = re.sub(r"\D", "", r.get("year", ""))[:4]
        t, tl = r.get("trade", ""), r.get("trade", "").lower()
        if tl.startswith("fit"):
            t = "Fitter"
        elif tl.startswith("elec"):
            t = "Electrician"
        elif tl.startswith("sew") or "silai" in tl:
            t = "Sewing Technology"
        elif "copa" in tl or "computer" in tl:
            t = "COPA"
        if r.get("name") and y:
            out.append({"year": y, "name": r["name"], "trade": t, "company": r.get("company", ""), "city": r.get("city", ""), "type": r.get("type") or "Job"})
    return out


def _logo_items():
    items = []
    for src, alt in site.logos:
        keys = set()
        a = re.sub(r"(?i)logo", "", alt).strip().lower()
        if a:
            keys.update({a, a.split()[0]})
        b = re.sub(r"(?i)logo|\.\w+$", "", os.path.basename(src)).lower()
        if b:
            keys.add(b)
        items.append({"s": src, "k": sorted(k for k in keys if len(k) > 2)})
    return items


LOGO_ITEMS = _logo_items()
DATA_JS = ("\n<script>window.SS_LOGOS = " + _json.dumps(LOGO_ITEMS) + ";</script>"
           f'\n<script src="all/data-sections.js?v={CSS_VERSION}" defer></script>')


def logo_for(company):
    c = (company or "").lower()
    for it in LOGO_ITEMS:
        if any(k in c for k in it["k"]):
            return it["s"]
    return ""


def record_stats_html(rows):
    years = {r["year"] for r in rows}
    companies = {r["company"].lower() for r in rows if r["company"]}
    appr = sum(1 for r in rows if r["type"].lower().startswith("appr"))
    tile = lambda n, l: (f'<div class="bg-white shadow-xl border-b-4 border-red-600 rounded-2xl p-5 md:p-6 text-center"><p class="text-3xl md:text-5xl font-extrabold text-blue-900">{n}</p>'
                         f'<p class="mt-1 text-xs md:text-sm uppercase tracking-wider text-gray-500">{l}</p></div>')
    return f'<div class="grid grid-cols-2 lg:grid-cols-4 gap-4 md:gap-6">{tile(f"{len(rows):,}", "Trainees placed")}{tile(len(years), "Years")}{tile(len(companies), "Companies")}{tile(appr, "Apprenticeships")}</div>'


NAMES_NOTE = '<p class="text-sm text-gray-500 mt-6">Trainees are listed with the institute&rsquo;s permission. List maintained by the Subh Sneh ITI placement cell.</p>'


def record_list_html(rows):
    """Same markup as listHTML() in all/data-sections.js, so the filters work on either."""
    years = sorted({r["year"] for r in rows}, reverse=True)
    trades = [t for t in TRADE_ORDER if any(r["trade"] == t for r in rows)]
    trs = ""
    for r in sorted(rows, key=lambda r: r["year"] + r["trade"] + r["name"], reverse=True):
        logo, appr = logo_for(r["company"]), r["type"].lower().startswith("appr")
        logo_html = (f'<img src="{logo}" alt="" loading="lazy" class="w-8 h-8 object-contain rounded bg-white border border-gray-100 p-0.5 flex-shrink-0">' if logo
                     else f'<span class="w-8 h-8 rounded bg-blue-50 text-blue-700 flex items-center justify-center flex-shrink-0 text-xs font-bold">{h((r["company"] or "?")[:1].upper())}</span>')
        name = r["name"] if SHOW_FULL_NAMES else short_name(r["name"])
        search = h(" ".join([name, r["company"], r["city"], r["trade"]]).lower())
        trs += (f'<tr class="pr-row block md:table-row bg-white md:bg-transparent rounded-xl shadow-sm md:shadow-none mb-3 md:mb-0 p-4 md:p-0 border-b border-gray-100" data-y="{h(r["year"])}" data-t="{h(r["trade"])}" data-s="{search}">'
                f'<td class="block md:table-cell md:px-4 md:py-3 font-extrabold text-gray-900">{h(name)}</td>'
                f'<td class="block md:table-cell md:px-4 md:py-1 text-sm md:text-base text-gray-700"><span class="inline-block w-2.5 h-2.5 rounded-full mr-2 align-middle" style="background:{TRADE_COLOR.get(r["trade"], "#999")}"></span>{h(r["trade"])}</td>'
                f'<td class="block md:table-cell md:px-4 md:py-3 mt-2 md:mt-0"><span class="flex items-center gap-2 font-semibold text-gray-800">{logo_html}{h(r["company"])}</span></td>'
                f'<td class="inline-block md:table-cell md:px-4 md:py-3 text-sm text-gray-600 mt-2 md:mt-0 mr-3">{h(r["city"])}</td>'
                f'<td class="inline-block md:table-cell md:px-4 md:py-3 text-sm text-gray-600 mr-3 tabular-nums">{h(r["year"])}</td>'
                f'<td class="inline-block md:table-cell md:px-4 md:py-3"><span class="inline-block text-xs font-bold px-2 py-0.5 rounded-full {"bg-yellow-100 text-yellow-800" if appr else "bg-green-100 text-green-800"}">{h(r["type"])}</span></td></tr>')
    chips = "".join(f'<button type="button" data-trade-chip="{h(t)}" aria-pressed="{"true" if t == "all" else "false"}" class="px-4 py-2 rounded-full text-sm font-bold border border-gray-200 bg-white text-blue-900 aria-pressed:bg-blue-900 aria-pressed:text-white aria-pressed:border-blue-900 transition">{"All trades" if t == "all" else h(t)}</button>' for t in ["all"] + trades)
    opts = '<option value="all">All years</option>' + "".join(f'<option value="{h(y)}">{h(y)}</option>' for y in years)
    return (f'<div class="flex flex-col md:flex-row md:items-center gap-3 mb-4"><label class="relative flex-1"><span class="sr-only">Search by name, company or city</span>'
            f'<span class="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400">{ic("search", "w-5 h-5")}</span>'
            f'<input data-pr="q" type="search" placeholder="Search name, company or city" class="w-full pl-11 pr-4 py-3 rounded-xl border border-gray-200 bg-white shadow-sm focus:outline-none focus:ring-4 focus:ring-blue-200"></label>'
            f'<label><span class="sr-only">Year</span><select data-pr="year" class="w-full md:w-auto px-4 py-3 rounded-xl border border-gray-200 bg-white shadow-sm font-semibold">{opts}</select></label></div>'
            f'<div class="flex flex-wrap gap-2 mb-6">{chips}</div><p data-pr="count" class="text-sm text-gray-500 mb-3" aria-live="polite"></p>'
            f'<div class="md:bg-white md:rounded-2xl md:shadow-xl md:overflow-hidden"><table class="w-full text-left"><thead class="hidden md:table-header-group bg-blue-900 text-white"><tr>'
            f'<th class="px-4 py-3">Name</th><th class="px-4 py-3">Trade</th><th class="px-4 py-3">Company</th><th class="px-4 py-3">City</th><th class="px-4 py-3">Year</th><th class="px-4 py-3">Type</th></tr></thead>'
            f'<tbody class="block md:table-row-group">{trs}</tbody></table></div>'
            f'<div class="text-center mt-6"><button data-pr="more" type="button" class="inline-flex items-center gap-2 bg-blue-800 text-white font-bold px-6 py-3 rounded-xl shadow hover:bg-blue-900 transition">Show more</button></div>'
            + NAMES_NOTE)


def placement_record_body(rows, preview=False):
    rows = clean_placements(rows)
    has = bool(rows)
    yrs = sorted({r["year"] for r in rows})
    banner = ('<div class="bg-yellow-300 text-blue-950 text-center font-extrabold py-3 px-4">PREVIEW WITH SAMPLE DATA &mdash; not published. Real names come from data/placements.csv</div>' if preview else "")
    static_stats = stats([("1350+", "Students placed"), ("25+", "Companies at Rojgar Mela 2025"), ("20+", "Companies at Mega Job Fair 2026"), ("56", "Jobs in one campus drive")])
    empty = note('Our year-wise list of placed trainees is being compiled and will appear here soon. Meanwhile, see the <a href="ins_placement.html" class="text-blue-700 font-bold underline">campus placement</a> page for our recruiters and job fairs.', "calendar")
    return (banner
            + hero("Placement record", [HOME, CR_PLACE], f"{len(yrs)} years &middot; {len(rows):,} trainees" if has else "Placements",
                   'Placement <span class="text-gradient">Record</span>, Year by Year',
                   "Trainees placed through our placement cell, year by year, with trade, company and city. Search by name or company, or filter by year and trade.", overlap=True)
            + '\n<div id="pr-root" data-csv="data/placements.csv" data-render="record">'
            + overlap(f'<div id="pr-stats">{record_stats_html(rows) if has else static_stats}</div>')
            + section(f'<div id="pr-chart-wrap">{placement_chart(rows) if has else ""}</div><div id="pr-empty"{" hidden" if has else ""}>{empty}</div>', pad="pt-16 md:pt-20 pb-8")
            + section(f'<div id="pr-listblock"{"" if has else " hidden"}>{record_list_html(rows) if has else ""}</div>', pad="py-8 md:py-12")
            + "\n</div>"
            + logos_strip(site, "Our recruiters")
            + cta("Your name could be on this list next")
            + rel("place", "cell", "fitter", "elec", "sew", "adm")
            + DATA_JS)


def placement_summary():
    rows = clean_placements(PLACEMENTS)
    has = bool(rows)
    return (f'\n<section id="pc-summary" class="pt-16 md:pt-20 pb-4" data-csv="data/placements.csv" data-render="summary"{"" if has else " hidden"}>'
            f'<div class="relative container mx-auto px-4"><div data-target>{placement_chart(rows) if has else ""}</div>'
            f'<div class="text-center mt-8">{button("placement-record.html", "See the full placement record", "users")}</div></div></section>')


def faculty_section():
    return ('\n<section class="bg-white py-16 md:py-24" data-csv="data/faculty.csv" data-render="faculty" hidden><div class="relative container mx-auto px-4">'
            + heading("Instructors", "Meet our instructors") + '<div data-target class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6"></div></div></section>')


def ensure_in_sitemap(path):
    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    if f"/{path}<" not in sm:
        sm = sm.replace("</urlset>", f"  <url><loc>https://subhsnehiti.com/{path}</loc><lastmod>2026-11-28</lastmod></url>\n</urlset>")
        open(sm_path, "w", encoding="utf-8").write(sm)
        print(f"added {path} to sitemap.xml")

ORG = ORG_SCHEMA  # shared with the homepage and the About page (sitekit.py)

REL.update({
    "guide": ("best-private-iti-kanpur.html", "How to choose an ITI", "A 10-point checklist", "check"),
    "govt": ("government-vs-private-iti-kanpur.html", "Government vs private ITI", "Which is better for you?", "building"),
    "contact": ("contact.html", "Contact &amp; location", "Govind Nagar, Kanpur", "pin"),
    "copa": ("copa.html", "ITI COPA", "1-year computer trade", "desktop"),
    "hindi": ("hindi.html", "हिंदी में जानकारी", "Information in Hindi", "chat"),
    "reviews": ("reviews.html", "Reviews", "Google, Justdial and Sulekha", "star"),
    "record": ("placement-record.html", "Placement record", "Year-wise list of placed trainees", "users"),
    "about": ("about.html", "About Subh Sneh ITI", "Key facts, trades and contact", "building"),
    "downloads": ("downloads.html", "Prospectus &amp; downloads", "Prospectus 2027-28 and checklists", "download"),
    "results": ("results.html", "Exams &amp; results", "How to check your ITI result", "star"),
    "career": ("career-guide.html", "Career guide", "Jobs and options after ITI", "trend"),
    "appr": ("iti-apprenticeship-guide.html", "Apprenticeship after ITI", "Stipend and how to apply", "badge"),
    "tree": ("tree.html", "Tree plantation drive", "Students and the environment", "leaf"),
})

# ------------------------------------------------------------------ Guide: best private ITI in Kanpur
GUIDE_FAQ = [
    ("Which is the best private ITI in Kanpur?", "It depends on the trade you want, the placement record, the fees and the recognition of the institute. Check NCVT/SCVT recognition, visit the workshop, ask for the year-wise placement list and read reviews before you decide. Subh Sneh Private ITI in Govind Nagar offers NCVT-approved Fitter and Electrician and Sewing Technology (COPA through a partner ITI), open to girls and boys, with a placement cell and scholarship support."),
    ("Is a certificate from a private ITI valid for government jobs?", "Yes. The certificate is issued by the council (NCVT or SCVT), not by the institute, so a certificate from a recognised private ITI is treated the same as one from a government ITI for the same trade."),
    ("How do I check whether an ITI is recognised?", "Ask the institute for its NCVT/SCVT affiliation and ITI code, and check it on the official DGT (dgt.gov.in) or UP SCVT (scvtup.in) websites. Subh Sneh ITI&rsquo;s NCVT MIS code is PU09002115 and its UP SCVT code is 2728."),
    ("What is the fee at a private ITI in Kanpur?", "Fees differ by institute and trade. At Subh Sneh ITI the tuition fee is decided by NCVT/DGT and the government each year; call 8840315353 for this session&rsquo;s fee. The UP Government scholarship reimburses approximately the whole tuition fee for eligible students."),
    ("Private or government ITI: which is better?", "Both give the same council certificate for the same trade. Government ITIs usually cost less but have limited seats; private ITIs offer more seats, including management seats. See our government vs private ITI guide."),
]
CHECK_ROWS = [
    ("1. Recognition", "Your certificate comes from NCVT/SCVT, so the institute and trade must be recognised.", "Fitter and Electrician are NCVT-approved (NCVT MIS code PU09002115). UP SCVT code 2728."),
    ("2. Your trade", "Not every ITI offers every trade.", "Fitter (60 seats), Electrician (40) and Sewing Technology (40); COPA (NCVT) through a partner ITI. All trades are open to girls."),
    ("3. Eligibility &amp; duration", "Make sure you qualify and know how long it takes.", "Fitter &amp; Electrician: class 10 with Science, 2 years. Sewing Technology: class 8, 1 year. COPA: class 10, 1 year."),
    ("4. Placement record", "Ask for a year-wise list of placed trainees with company names.", "Placement cell; Rojgar Mela 2025 (25+ companies) and Mega Job Fair 2026 (20+); 1350+ students placed."),
    ("5. Apprenticeships", "Paid on-the-job training is often the first step to a job.", "Support for government and private apprenticeships."),
    ("6. Workshops &amp; labs", "ITI is practical: you need machines and tools to practise on.", "Workshops for Fitter and Electrician, a sewing lab and a computer lab."),
    ("7. Instructors", "Experienced instructors make the difference.", "15+ instructors with practical and theoretical knowledge."),
    ("8. Fees &amp; scholarships", "Know the total cost and whether a scholarship can cover it.", "Fee set by NCVT/DGT and the government; the UP scholarship reimburses approx. the whole tuition fee."),
    ("9. Location", "A short daily journey keeps attendance high.", "Govind Nagar, near Nandlal Chauraha, Kanpur."),
    ("10. Reviews &amp; a visit", "Read Google and Justdial reviews, then see the campus yourself.", "Read our reviews and visit the campus before you decide."),
]
PAGES["best-private-iti-kanpur.html"] = dict(
    title="Best Private ITI in Kanpur: How to Choose | Subh Sneh ITI",
    desc="How to choose the best private ITI in Kanpur: check NCVT/SCVT recognition, trades, placement record, fees, scholarships and facilities, with a 10-point checklist.",
    crumbs=[HOME, CR_ADM, ("How to choose an ITI", None)],
    schema=[faq_schema(GUIDE_FAQ)],
    body=lambda: hero("How to choose an ITI", [HOME, CR_ADM], "Admission guide",
                      'How to choose the <span class="text-gradient">best private ITI</span> in Kanpur',
                      "Kanpur has many private ITIs. Use this 10-point checklist before you take admission, and see how Subh Sneh Private ITI in Govind Nagar measures up.",
                      img=("Gallery/gallery1/25.jpg", "Trainees doing bench work in the workshop at Subh Sneh ITI", 806, 604),
                      floats=[("badge", "NCVT / SCVT", "Check recognition"), ("briefcase", "Placement", "Ask for the record")])
    + section(heading("Checklist", "10 things to check before you take admission") + compare_table(["What to check", "Why it matters", "At Subh Sneh ITI"], CHECK_ROWS, hl=2))
    + section(heading("Trades", "Trades at Subh Sneh ITI") + trade_cards(), bg="white")
    + section(heading("Questions", "Choosing an ITI: FAQ") + faq(GUIDE_FAQ), narrow=True)
    + cta("Visit Subh Sneh ITI and compare for yourself")
    + rel("about", "govt", "adm", "place", "reviews", "contact"),
)

# ------------------------------------------------------------------ Guide: government vs private ITI
GVP_FAQ = [
    ("Which is better, a government or a private ITI?", "Both lead to the same NCVT/SCVT certificate for the same trade. Government ITIs usually charge lower fees but have limited seats allotted strictly on merit. Private ITIs offer more seats, including management seats. Compare workshops, placement records and reviews of the actual institutes."),
    ("Is the certificate the same from a government and a private ITI?", "Yes. The certificate is issued by the council (NCVT or SCVT), not by the institute, so it is the same for the same trade."),
    ("Which is the best government ITI in Kanpur?", "Government ITI seats are allotted on merit through UP SCVT online counselling, so your class 10 marks decide where you get a seat. Check each institute&rsquo;s trades and seats on the UP SCVT portal. If you also want a private option, Subh Sneh ITI (SCVT code 2728) is in Govind Nagar."),
    ("Are fees higher at private ITIs?", "Usually, yes. But the UP Government scholarship reimburses approximately the whole tuition fee for eligible students as per government rules."),
    ("Can I apply to government and private ITIs together?", "Yes. You apply through the same UP SCVT portal, where you choose your preferred institutes and trades."),
]
PAGES["government-vs-private-iti-kanpur.html"] = dict(
    title="Government vs Private ITI in Kanpur: Which Is Better? | Subh Sneh",
    desc="Government or private ITI in Kanpur? Compare admission, seats, fees, scholarships, certificates and placements, and see how to apply for both through UP SCVT.",
    crumbs=[HOME, CR_ADM, ("Government vs private ITI", None)],
    schema=[faq_schema(GVP_FAQ)],
    body=lambda: hero_panel("Government vs private ITI", [HOME, CR_ADM], "Admission guide",
                            'Government vs private ITI in Kanpur: <span class="text-gradient">which is better?</span>',
                            "Both lead to the same NCVT/SCVT certificate for the same trade. The differences are in seats, fees, admission routes and the facilities of each institute.",
                            "building", ["Same council certificate", "Both through UP SCVT online counselling", "Private ITIs also have management seats"])
    + section(heading("Comparison", "Government ITI vs private ITI") + compare_table(
        ["", "Government ITI", "Private ITI (e.g. Subh Sneh ITI)"],
        [("Certificate", "Issued by NCVT/SCVT", "Issued by NCVT/SCVT: the same for the same trade"),
         ("Admission", "UP SCVT online merit counselling", "UP SCVT online merit counselling, plus management seats (offline)"),
         ("Seats", "Limited; high cut-offs in popular trades", "More seat options, including management seats"),
         ("Fees", "Usually lower", "Usually higher; the UP scholarship can reimburse approx. the whole tuition fee"),
         ("Facilities &amp; placement", "Varies by institute", "Varies: check the workshop, placement record and reviews")], hl=2))
    + section(heading("How to apply", "How ITI admission works in Uttar Pradesh") + steps([
        ("Register on the UP SCVT portal", f'Fill in your details and choose your preferred institutes and trades. <a href="{SCVT}" target="_blank" rel="noopener" class="text-blue-700 font-bold underline">scvtup.in</a>'),
        ("Merit list", "Seats are allotted on merit, based on your class 10 score."),
        ("Check your allotment", "You get a trade and an institute based on your rank."),
        ("Document verification", "Report to the allotted institute with your documents.")])
        + '<div class="mt-10">' + note('Did not get the government seat you wanted? Subh Sneh ITI offers NCVT-approved Fitter and Electrician trades and Sewing Technology (COPA through a partner ITI), with management seats as well as SCVT online admission (ITI code 2728). <a href="fee.html" class="text-blue-700 font-bold underline">See the admission process</a>.', "bulb") + "</div>", bg="white", narrow=True)
    + section(heading("Questions", "Government vs private ITI: FAQ") + faq(GVP_FAQ), narrow=True)
    + cta("Talk to us about your options")
    + rel("guide", "adm", "gov", "place", "career", "contact"),
)

# ------------------------------------------------------------------ Contact & location
PAGES["contact.html"] = dict(
    title="Contact Subh Sneh ITI, Govind Nagar, Kanpur | Address &amp; Map",
    desc="Address, phone, office hours (Mon-Sat, 10 AM-5:30 PM), map and directions for Subh Sneh Private ITI, Govind Nagar, Kanpur 208006: 1 km from Govindpuri station, 1.5 km from Baradevi metro.",
    crumbs=[HOME, ("Contact", None)],
    footer_map=False,  # this page shows the route map + Google map itself
    schema=[ORG] if ORG else [],
    body=lambda: hero("Contact", [HOME], "Private ITI in Govind Nagar, Kanpur",
                      'Contact <span class="text-gradient">Subh Sneh ITI</span>',
                      f"Visit us at {ADDRESS}, Monday to Saturday from 10:00 AM to 5:30 PM, or call 8840315353 for admission enquiries.",
                      img=("image/og-image.jpg", "Subh Sneh Private ITI building, Govind Nagar, Kanpur", 1200, 630), overlap=True,
                      floats=[("pin", "Govind Nagar", "Near Nandlal Chauraha"), ("phone", "8840315353", "Admissions")])
    + overlap(f"""<div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-4 md:gap-6">
        <div class="reveal bg-white rounded-2xl shadow-xl p-6 border-b-4 border-red-600"><span class="w-12 h-12 rounded-xl bg-gradient-to-br from-blue-600 to-blue-900 text-white flex items-center justify-center mb-3">{ic("pin")}</span>
            <h2 class="font-extrabold text-xl text-gray-900 mb-1">Address</h2><p class="text-gray-700">126/28 S Block, Govind Nagar, Kanpur, Uttar Pradesh 208006<br>Near Nandlal Chauraha</p>
            <a href="{MAPS}" target="_blank" rel="noopener" class="inline-flex items-center gap-2 mt-3 font-bold text-blue-800 hover:text-red-600">{ic("map", "w-5 h-5")}Get directions</a></div>
        <div class="reveal reveal-d1 bg-white rounded-2xl shadow-xl p-6 border-b-4 border-red-600"><span class="w-12 h-12 rounded-xl bg-gradient-to-br from-blue-600 to-blue-900 text-white flex items-center justify-center mb-3">{ic("phone")}</span>
            <h2 class="font-extrabold text-xl text-gray-900 mb-1">Phone</h2><p class="text-gray-700"><a href="tel:+918840315353" class="block text-2xl font-extrabold text-blue-900 hover:text-red-600">8840315353</a><span class="block text-sm text-gray-500 mt-1">Also: <a href="tel:+917668045002" class="hover:text-red-600">7668045002</a>, <a href="tel:+916388880489" class="hover:text-red-600">6388880489</a></span></p></div>
        <div class="reveal reveal-d2 bg-white rounded-2xl shadow-xl p-6 border-b-4 border-red-600"><span class="w-12 h-12 rounded-xl bg-gradient-to-br from-blue-600 to-blue-900 text-white flex items-center justify-center mb-3">{ic("clock")}</span>
            <h2 class="font-extrabold text-xl text-gray-900 mb-1">Office hours</h2><p class="text-gray-700">Monday to Saturday<br><strong class="text-blue-900">10:00 AM &ndash; 5:30 PM</strong></p></div>
        <div class="reveal reveal-d3 bg-white rounded-2xl shadow-xl p-6 border-b-4 border-red-600"><span class="w-12 h-12 rounded-xl bg-gradient-to-br from-blue-600 to-blue-900 text-white flex items-center justify-center mb-3">{ic("form")}</span>
            <h2 class="font-extrabold text-xl text-gray-900 mb-1">Email &amp; enquiry</h2><p class="text-gray-700"><a href="mailto:subhsnehiti@gmail.com" class="font-bold text-blue-900 hover:text-red-600 break-all">subhsnehiti@gmail.com</a></p>
            <a href="{FORM}" class="inline-flex items-center gap-2 mt-3 font-bold text-blue-800 hover:text-red-600">{ic("form", "w-5 h-5")}Online admission form</a></div>
    </div>""")
    + section(heading("Directions", "How to reach us") + cards([
        ("train", "By train", "Govindpuri railway station is about 1 km away, a 15-minute walk. Kanpur Central is about 5 km away."),
        ("map", "By metro", "The nearest metro station is Baradevi, about 1.5 km away: a 20-minute walk or a short e-rickshaw ride."),
        ("users", "By bus or auto", "Ask for Nandlal Chauraha, Govind Nagar. Local buses and autos run on these routes."),
        ("pin", "Last turn", "From Nandlal Chauraha go 200 m south on Barra Bypass Road (towards Parag Dairy) and turn left at the Indian Oil petrol pump (Shani Dev Mandir is opposite). We are 400 m ahead on the left.")],
        cols="sm:grid-cols-2 lg:grid-cols-4"), bg="white")
    + section(heading("Route map", "Map: how to reach Subh Sneh ITI", sub="Routes from Nandlal Chauraha, Govindpuri railway station and Baradevi metro station, measured along the streets.")
              + route_map_figure())
    + section(heading("Google Maps", "Find us on Google Maps", sub="Tap Get directions to start navigation from where you are.") + google_map_card(), bg="white")
    + cta("We would love to show you around")
    + rel("about", "adm", "reviews", "fitter", "elec", "hindi"),
)

# ------------------------------------------------------------------ COPA
COPA_FAQ = [
    ("Is COPA available at Subh Sneh ITI?", "COPA is currently offered through our partner ITI, and Subh Sneh ITI&rsquo;s own COPA seats are coming soon. Call 8840315353 for admission details."),
    ("Who can apply for COPA?", "Students who have passed class 10 can apply for COPA."),
    ("How long is the ITI COPA course?", "COPA (Computer Operator and Programming Assistant) is a 1-year NCVT computer trade."),
    ("What jobs can I get after COPA?", "Computer operator, data entry operator and computer instructor jobs, or self-employment."),
    ("Can girls do COPA?", "Yes. All trades at Subh Sneh ITI, including COPA, are open to girls and boys."),
]
PAGES["copa.html"] = dict(
    title="ITI COPA Course in Kanpur (NCVT) | Subh Sneh Private ITI",
    desc="COPA (Computer Operator and Programming Assistant), a 1-year NCVT computer trade for class 10 pass students, offered through Subh Sneh ITI&rsquo;s partner ITI in Kanpur; own seats coming soon.",
    crumbs=[HOME, ("Trades", None), ("COPA", None)],
    schema=[faq_schema(COPA_FAQ)],
    body=lambda: hero_panel("COPA", [HOME, ("Trades", None)], "Computer trade",
                            'ITI <span class="text-gradient">COPA</span> Course in Kanpur',
                            "COPA (Computer Operator and Programming Assistant) is a 1-year NCVT computer trade. It is currently offered through our partner ITI, and Subh Sneh ITI&rsquo;s own COPA seats are coming soon.",
                            "desktop", ["1-year NCVT computer trade", "For class 10 pass students", "Now through a partner ITI; own seats coming soon"], overlap=True,
                            badges=[ic("badge", "w-4 h-4 text-yellow-300") + "NCVT", ic("users", "w-4 h-4 text-yellow-300") + "Open to girls &amp; boys"], form=FORM + "?trade=copa")
    + overlap(fact_cards([("clock", "Duration", "1 year"), ("badge", "Recognition", "NCVT"), ("cap", "Eligibility", "Class 10 pass"), ("users", "Seats", "Own seats coming soon")]))
    + section(img_text("image/PPTImg/p06_copa.webp", "COPA trade at Subh Sneh ITI: 1-year course and job opportunities after COPA",
        eyebrow("About the trade") + '<h2 class="text-3xl md:text-4xl font-extrabold text-gray-900 mb-6">What is ITI COPA?</h2>'
        + checks(["COPA stands for Computer Operator and Programming Assistant.", "It is a 1-year, computer-related NCVT trade.",
                  "It is currently offered through our partner ITI; Subh Sneh ITI&rsquo;s own COPA seats are coming soon.",
                  "Eligibility: class 10 pass. Call 8840315353 for admission details."]), 1440, 810))
    + section(heading("Careers", "Jobs after ITI COPA") + chips(["Computer operator", "Data entry operator", "Computer instructor", "Self-employment"], "briefcase"), bg="white")
    + section(heading("Questions", "COPA FAQ") + faq(COPA_FAQ), narrow=True)
    + cta("Ask us about COPA admission", form=FORM + "?trade=copa")
    + rel("lab", "fitter", "elec", "sew", "adm", "place"),
)

# ------------------------------------------------------------------ Hindi page
HI_FAQ = [
    ("कानपुर में सबसे अच्छा प्राइवेट आईटीआई कौन सा है?", "सबसे अच्छा आईटीआई आपके ट्रेड, प्लेसमेंट रिकॉर्ड, फीस और मान्यता पर निर्भर करता है। एडमिशन से पहले NCVT/SCVT मान्यता, वर्कशॉप, साल-वार प्लेसमेंट सूची और छात्रवृत्ति ज़रूर जाँचें, और कैंपस देखने जाएँ। शुभ स्नेह प्राइवेट आईटीआई, गोविंद नगर में NCVT मान्यता प्राप्त फिटर और इलेक्ट्रीशियन ट्रेड, प्लेसमेंट सेल और छात्रवृत्ति सहायता उपलब्ध है।"),
    ("क्या शुभ स्नेह आईटीआई NCVT से मान्यता प्राप्त है?", "हाँ। शुभ स्नेह प्राइवेट आईटीआई के फिटर और इलेक्ट्रीशियन ट्रेड NCVT (भारत सरकार, DGT) से मान्यता प्राप्त हैं। संस्थान का NCVT MIS आईटीआई कोड PU09002115 है और UP SCVT आईटीआई कोड 2728 है।"),
    ("आईटीआई एडमिशन 2027 कब से शुरू होगा?", "शुभ स्नेह आईटीआई में 2027-28 सत्र के लिए एडमिशन जून 2027 से 28 अगस्त 2027 तक होंगे। कार्यालय सोमवार से शनिवार, सुबह 10:00 से शाम 5:30 तक खुला रहता है।"),
    ("क्या लड़कियाँ आईटीआई में एडमिशन ले सकती हैं?", "हाँ। शुभ स्नेह आईटीआई के सभी ट्रेड, फिटर, इलेक्ट्रीशियन, सीविंग टेक्नोलॉजी और कोपा, लड़कियों और लड़कों दोनों के लिए खुले हैं।"),
    ("किस ट्रेड में कितनी सीटें हैं?", "2026-27 के लिए: फिटर 60, इलेक्ट्रीशियन 40 और सीविंग टेक्नोलॉजी 40 सीटें। कोपा अभी सहयोगी आईटीआई के माध्यम से; हमारी अपनी कोपा सीटें जल्द।"),
    ("शुभ स्नेह आईटीआई में एडमिशन कैसे लें?", "ऑनलाइन: UP SCVT पोर्टल पर रजिस्ट्रेशन करें, Subh Sneh ITI (आईटीआई कोड 2728) और अपना ट्रेड चुनें; 10वीं के अंकों के आधार पर मेरिट से सीट मिलती है। ऑफलाइन: मैनेजमेंट सीट के लिए दस्तावेज़ लेकर संस्थान आएँ और एडमिशन फॉर्म भरें।"),
    ("आईटीआई एडमिशन के लिए कौन से दस्तावेज़ चाहिए?", "आधार कार्ड, 10वीं की मार्कशीट (सीविंग टेक्नोलॉजी के लिए 8वीं) और 4 पासपोर्ट साइज़ फोटो।"),
    ("क्या प्राइवेट आईटीआई का सर्टिफिकेट सरकारी नौकरी के लिए मान्य है?", "हाँ। सर्टिफिकेट संस्थान नहीं, बल्कि काउंसिल (NCVT या SCVT) जारी करती है, इसलिए मान्यता प्राप्त प्राइवेट आईटीआई का सर्टिफिकेट उसी ट्रेड में सरकारी आईटीआई के सर्टिफिकेट के बराबर माना जाता है।"),
    ("क्या आईटीआई में छात्रवृत्ति मिलती है?", "हाँ। उत्तर प्रदेश सरकार की छात्रवृत्ति सभी वर्गों के छात्रों के लिए है; पंजीकरण लगभग 1 जुलाई से शुरू होता है और सरकारी नियमों के अनुसार लगभग पूरी ट्यूशन फीस की प्रतिपूर्ति होती है।"),
    ("शुभ स्नेह आईटीआई कहाँ है?", "126/28 एस ब्लॉक, गोविंद नगर, कानपुर – 208006, नंदलाल चौराहे के पास; गोविंदपुरी रेलवे स्टेशन से लगभग 1 किमी और बारादेवी मेट्रो स्टेशन से लगभग 1.5 किमी। फोन: 8840315353।"),
]
HREFLANG = ('\n<link rel="alternate" hreflang="en" href="https://subhsnehiti.com/">'
            '\n<link rel="alternate" hreflang="hi" href="https://subhsnehiti.com/hindi.html">'
            '\n<link rel="alternate" hreflang="x-default" href="https://subhsnehiti.com/">')
PAGES["hindi.html"] = dict(
    lang="hi", extra_head=HREFLANG,
    title="शुभ स्नेह प्राइवेट आईटीआई, गोविंद नगर, कानपुर | आईटीआई एडमिशन",
    desc="कानपुर के गोविंद नगर में मान्यता प्राप्त प्राइवेट आईटीआई: फिटर, इलेक्ट्रीशियन, सीविंग टेक्नोलॉजी और कोपा ट्रेड, एडमिशन, प्लेसमेंट और छात्रवृत्ति की जानकारी। कॉल: 8840315353",
    crumbs=[("होम", "/"), ("हिंदी", None)],
    schema=[faq_schema(HI_FAQ)],
    body=lambda: hero("हिंदी", [("होम", "/")], "कानपुर का मान्यता प्राप्त प्राइवेट आईटीआई",
                      'शुभ स्नेह <span class="text-gradient">प्राइवेट आईटीआई</span>, गोविंद नगर, कानपुर',
                      "2012 से गोविंद नगर, कानपुर में स्थित एनसीवीटी मान्यता प्राप्त प्राइवेट आईटीआई। फिटर, इलेक्ट्रीशियन, सीविंग टेक्नोलॉजी (सिलाई) और कोपा ट्रेड में प्रैक्टिकल ट्रेनिंग, प्लेसमेंट सेल और छात्रवृत्ति सहायता।",
                      img=("image/og-image.jpg", "शुभ स्नेह प्राइवेट आईटीआई की बिल्डिंग, गोविंद नगर, कानपुर", 1200, 630), overlap=True, lang="hi",
                      floats=[("users", "1350+", "छात्रों का प्लेसमेंट"), ("star", "2012 से", "गोविंद नगर में")])
    + overlap(stats([("4", "ट्रेड"), ("15+", "प्रशिक्षक"), ("1350+", "छात्रों का प्लेसमेंट"), ("1500+", "संतुष्ट छात्र")]))
    + section(heading("हमारे ट्रेड", "आईटीआई ट्रेड, अवधि और योग्यता") + cards([
        ("wrench", '<a href="fitter-hindi.html" class="inline-block py-1 hover:text-blue-800">फिटर</a>', "2 वर्ष (4 सेमेस्टर) · 10वीं पास (विज्ञान) · NCVT · 60 सीटें"),
        ("bolt", '<a href="electrician-hindi.html" class="inline-block py-1 hover:text-blue-800">इलेक्ट्रीशियन</a>', "2 वर्ष · 10वीं पास (विज्ञान) · NCVT · 40 सीटें"),
        ("scissors", '<a href="sewing-hindi.html" class="inline-block py-1 hover:text-blue-800">सीविंग टेक्नोलॉजी (सिलाई)</a>', "1 वर्ष · 8वीं पास · 40 सीटें"),
        ("desktop", '<a href="copa.html" class="inline-block py-1 hover:text-blue-800">कोपा (कंप्यूटर)</a>', "1 वर्ष · 10वीं पास · NCVT · अभी सहयोगी आईटीआई के माध्यम से; हमारी अपनी सीटें जल्द")], cols="sm:grid-cols-2 lg:grid-cols-4"))
    + section(heading("एडमिशन", "शुभ स्नेह आईटीआई में एडमिशन कैसे लें") + f"""
        <div class="grid lg:grid-cols-2 gap-10">
            <div><h3 class="reveal text-2xl font-extrabold text-gray-900 mb-5">ऑनलाइन: UP SCVT मेरिट (10वीं के अंकों पर)</h3>
            {steps([("UP SCVT पोर्टल पर रजिस्ट्रेशन करें", f'बुनियादी जानकारी भरें, <strong>Subh Sneh ITI (आईटीआई कोड 2728)</strong> और अपना ट्रेड चुनें। <a href="{SCVT}" target="_blank" rel="noopener" class="text-blue-700 font-semibold underline">SCVT पोर्टल</a>'),
                    ("मेरिट सूची का इंतज़ार करें", ""), ("अपना आवंटन परिणाम देखें", "रैंक के आधार पर ट्रेड और संस्थान मिलेगा।"),
                    ("दस्तावेज़ जमा करें", "सत्यापन के लिए दस्तावेज़ लेकर संस्थान आएँ।"), ("बाकी प्रक्रिया संस्थान करेगा", "SCVT रजिस्ट्रेशन, NCVT सत्यापन और डेटा माइग्रेशन।")])}</div>
            <div><h3 class="reveal text-2xl font-extrabold text-gray-900 mb-5">ऑफलाइन: मैनेजमेंट सीट</h3>
            {steps([("दस्तावेज़ तैयार रखें", "आधार कार्ड, 10वीं (या 8वीं) की मार्कशीट और 4 पासपोर्ट साइज़ फोटो।"), ("संस्थान आएँ", "126/28 एस ब्लॉक, गोविंद नगर, कानपुर – 208006 (नंदलाल चौराहे के पास)।"),
                    ("एडमिशन फॉर्म लें", "प्रधानाचार्य कार्यालय से।"), ("फॉर्म भरकर जमा करें", ""), ("बाकी प्रक्रिया संस्थान करेगा", "SCVT रजिस्ट्रेशन और NCVT सत्यापन।")])}</div>
        </div>""", bg="white")
    + section(note("<strong>एडमिशन 2027-28:</strong> जून 2027 से 28 अगस्त 2027 तक। सभी ट्रेड (फिटर, इलेक्ट्रीशियन, सीविंग टेक्नोलॉजी और कोपा) में लड़कियाँ और लड़के दोनों प्रवेश ले सकते हैं। कार्यालय समय: सोमवार से शनिवार, सुबह 10:00 से शाम 5:30 तक।", "calendar"), narrow=True, pad="py-10 md:py-12")
    + section(heading("फीस और छात्रवृत्ति", "फीस, छात्रवृत्ति और आयु सीमा") + note("ट्यूशन फीस हर साल NCVT/DGT और सरकार द्वारा तय की जाती है; इस सत्र की फीस के लिए 8840315353 या 7668045002 पर कॉल करें। उत्तर प्रदेश सरकार की छात्रवृत्ति से सरकारी नियमों के अनुसार लगभग पूरी ट्यूशन फीस की प्रतिपूर्ति होती है (पंजीकरण लगभग 1 जुलाई से)। अधिकतम आयु लगभग 35 वर्ष है।", "cash"), narrow=True)
    + section(heading("प्लेसमेंट", "प्लेसमेंट और रोज़गार") + cards([
        ("briefcase", "प्लेसमेंट सेल", "प्रधानाचार्य के अधीन प्लेसमेंट सेल; कैंपस इंटरव्यू और जॉब फेयर।"),
        ("calendar", "रोजगार मेला 2025", "25 से अधिक कंपनियाँ कैंपस इंटरव्यू के लिए आईं।"),
        ("calendar", "मेगा जॉब फेयर 2026", "20 से अधिक कंपनियाँ कैंपस इंटरव्यू के लिए आईं।"),
        ("badge", "अप्रेंटिसशिप", "सरकारी और प्राइवेट अप्रेंटिसशिप में सहायता।")], cols="sm:grid-cols-2 lg:grid-cols-4"), bg="white")
    + logos_strip(site, "इन कंपनियों में हमारे प्रशिक्षुओं का चयन हुआ है", lang="hi")
    + section(heading("सुविधाएँ", "कैंपस की सुविधाएँ") + chips(["कंप्यूटर लैब (मुफ़्त वाई-फाई)", "मुफ़्त लाइब्रेरी", "योग कक्षाएँ", "स्वास्थ्य जाँच शिविर", "स्टूडेंट काउंसिल और क्लब", "पावर बैकअप"], "check"))
    + section(heading("सही आईटीआई चुनें", "कानपुर में सबसे अच्छा प्राइवेट आईटीआई कैसे चुनें?") + checks([
        "NCVT/SCVT मान्यता और आईटीआई कोड जाँचें; शुभ स्नेह आईटीआई का NCVT MIS कोड PU09002115 और SCVT कोड 2728 है।", "देखें कि आपका ट्रेड उपलब्ध है और आप उसकी योग्यता पूरी करते हैं।",
        "साल-वार प्लेसमेंट सूची और कंपनियों के नाम माँगें।", "वर्कशॉप और लैब में मशीनें और औज़ार देखें।",
        "कुल फीस और छात्रवृत्ति की जानकारी लें।", "Google और Justdial पर रिव्यू पढ़ें और कैंपस ज़रूर देखें।"]), bg="white", narrow=True)
    + section(heading("सवाल-जवाब", "अक्सर पूछे जाने वाले प्रश्न") + faq(HI_FAQ), narrow=True)
    + section(heading("कैसे पहुँचें", "शुभ स्नेह आईटीआई कैसे पहुँचें") + cards([
        ("train", "ट्रेन से", "गोविंदपुरी रेलवे स्टेशन 1 किमी के अंदर; कानपुर सेंट्रल लगभग 5 किमी दूर।"),
        ("map", "मेट्रो से", "सबसे नज़दीकी मेट्रो स्टेशन बारादेवी, 1.5 किमी से कम दूरी पर।"),
        ("users", "बस या ऑटो से", "इन रूटों पर लोकल बसें और ऑटो चलते हैं।"),
        ("clock", "कार्यालय समय", "सोमवार से शनिवार, सुबह 10:00 से शाम 5:30 तक।")], cols="sm:grid-cols-2 lg:grid-cols-4"), bg="white")
    + cta("आज ही एडमिशन के लिए संपर्क करें", text="हमसे मिलें: 126/28 एस ब्लॉक, गोविंद नगर, कानपुर – 208006 (नंदलाल चौराहे के पास), या कॉल करें 8840315353, 7668045002, 6388880489।", lang="hi")
    + related([("fee.html", "एडमिशन और फीस", "पूरी जानकारी (English)", "form"), ("ins_placement.html", "प्लेसमेंट", "कंपनियाँ और जॉब फेयर (English)", "briefcase"),
               ("gov_scholarship.html", "छात्रवृत्ति", "दस्तावेज़ और तारीख (English)", "cash"), ("fitter-hindi.html", "फिटर", "2 वर्ष, 10वीं पास", "wrench"),
               ("electrician-hindi.html", "इलेक्ट्रीशियन", "2 वर्ष, 10वीं पास", "bolt"), ("sewing-hindi.html", "सीविंग टेक्नोलॉजी", "1 वर्ष, 8वीं पास", "scissors"),
               ("iti-ke-baad-kya-kare.html", "आईटीआई के बाद क्या करें?", "करियर गाइड", "trend"), ("iti-ke-baad-sarkari-naukri.html", "आईटीआई के बाद सरकारी नौकरी", "रेलवे, PSU, बिजली विभाग", "building"), ("contact.html", "संपर्क और पता", "मैप और रास्ता", "pin")], title="और जानकारी"),
)


# ------------------------------------------------------------------ titles/descriptions that override the defaults
META_OVERRIDE = {
    "WhySubhSnehITIBest.html": (None, "Why students choose Subh Sneh Private ITI, Kanpur: NCVT trades, a placement cell, apprenticeships, scholarships, student councils and campus facilities."),
    "best-private-iti-kanpur.html": (None, "How to choose the best private ITI in Kanpur: check NCVT/SCVT recognition, trades, placement record, fees and facilities with our 10-point checklist."),
    "contact.html": (None, "Address, phone, office hours (Mon-Sat, 10 AM-5:30 PM) and map for Subh Sneh Private ITI, Govind Nagar, Kanpur: 1 km from Govindpuri station."),
    "copa.html": (None, "ITI COPA in Kanpur: a 1-year NCVT computer trade for class 10 pass students, now through Subh Sneh ITI's partner ITI, with our own seats coming soon."),
    "fee.html": (None, "ITI admission 2027-28 in Kanpur runs from June to 28 Aug 2027: eligibility, seats, documents, online SCVT admission (ITI code 2728) and management seats."),
    "ins_placement.html": (None, "Campus placement at Subh Sneh Private ITI, Kanpur: recruiters, Rojgar Mela 2025, Mega Job Fair 2026, companies that hired our trainees and apprenticeships."),
}


# ------------------------------------------------------------------ build
if __name__ == "__main__":
    for rel_path, cfg in PAGES.items():
        t_o, d_o = META_OVERRIDE.get(rel_path, (None, None))
        html_doc = page(site, rel_path, cfg["crumbs"], cfg["body"](), title=t_o or cfg.get("title"), desc=d_o or cfg.get("desc"), schema=cfg.get("schema", ()),
                        lang=cfg.get("lang", "en"), extra_head=cfg.get("extra_head", ""), footer_map=cfg.get("footer_map", True))
        open(os.path.join(ROOT, rel_path), "w", encoding="utf-8").write(html_doc)
        print(f"built {rel_path} ({len(html_doc) // 1024} KB)")
    for entry in GALLERIES:
        html_doc, n = gallery_page(entry)
        open(os.path.join(ROOT, entry[0]), "w", encoding="utf-8").write(html_doc)
        print(f"built {entry[0]} ({n} photos, {len(html_doc) // 1024} KB)")
    # placement record: always built; it shows a "being compiled" note until data/placements.csv has rows,
    # and the shared script fills it from the CSV on the server, so staff can upload data later without a rebuild
    rec_title, rec_desc = "Placement Record, Year by Year | Subh Sneh Private ITI", "Year-wise list of Subh Sneh ITI trainees placed in jobs and apprenticeships, with trade, company and city. Search by name or company."
    rec_crumbs = [HOME, CR_PLACE, ("Placement record", None)]
    doc = page(site, "placement-record.html", rec_crumbs, placement_record_body(PLACEMENTS), title=rec_title, desc=rec_desc,
               noindex=not clean_placements(PLACEMENTS))  # an empty "being compiled" page is thin content
    open(os.path.join(ROOT, "placement-record.html"), "w", encoding="utf-8").write(doc)
    print(f"built placement-record.html ({len(clean_placements(PLACEMENTS))} trainees in data/placements.csv)")
    sample = load_csv("placements_EXAMPLE.csv")
    if sample:
        os.makedirs(os.path.join(ROOT, "_src", "preview"), exist_ok=True)
        doc = page(site, "_src/preview/placement-record.html", rec_crumbs, placement_record_body(sample, preview=True), title="PREVIEW " + rec_title, desc=rec_desc, noindex=True)
        open(os.path.join(ROOT, "_src", "preview", "placement-record.html"), "w", encoding="utf-8").write(doc)
        print(f"wrote preview _src/preview/placement-record.html ({len(sample)} sample rows)")
