"""Build fitter.html, electrician.html and sewing.html (v2 design).
Run from the site folder:  python3 _src/build_trades.py .   then rebuild CSS (see tailwind.config.js).
NOTE: this overwrites those three pages, so make content changes here, not in the HTML.
Header/footer are copied from index.html so all pages stay in sync. Facts come from the old trade pages and
the institute's own slides; no new claims are added."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitekit import contact_bar, set_lang_switch, course_schema, head_meta, og_image_for, CSS_VERSION, footer_variants  # noqa: E402
import html as _html  # noqa: E402

SITE = sys.argv[1]
BASE = "https://subhsnehiti.com/"
FORM = "admission-enquiry.html"  # on-site enquiry form; trade pages add ?trade=<name> so the trade is ticked
MAPS = "https://www.google.com/maps/search/?api=1&query=Subhsneh+Pvt.+ITI%2C+Govind+Nagar%2C+Kanpur"
ADDRESS = "126/28 S Block, Govind Nagar, Kanpur - 208006 (near Nandlal Chauraha)"
RS = "&#8377;"

# ---------------------------------------------------------------- shared parts from the homepage
home = open(os.path.join(SITE, "index.html"), encoding="utf-8").read()
header = home[home.index('    <div class="bg-red-600'):home.index("</header>") + len("</header>")]
footer = footer_variants(home[home.index('<footer class="bg-gray-900'):home.index("</footer>") + len("</footer>")])[0]  # with the Google map
style = re.search(r"(?s)<style>.*?</style>", home).group(0)
assert header.count('href="#"') == 2
header = header.replace('href="#"', 'href="/"')
logo_old = '            <div class="flex items-center space-x-2 sm:space-x-3 min-w-0">\n                <img src="image/logo.webp"'
end_old = 'SCVT: 2728</span></p>\n                </div>\n            </div>'
assert header.count(logo_old) == 1 and header.count(end_old) == 1
header = header.replace(logo_old, '            <a href="/" class="flex items-center space-x-2 sm:space-x-3 min-w-0">\n                <img src="image/logo.webp"')
header = header.replace(end_old, 'SCVT: 2728</span></p>\n                </div>\n            </a>')

LOGOS = [("image/CompanyLogo/TataMotors.webp", "Tata Motors"), ("image/CompanyLogo/MarutiSuzukiLogo.webp", "Maruti Suzuki"),
         ("image/CompanyLogo/HeroMotocorpLogo.webp", "Hero MotoCorp"), ("image/CompanyLogo/L&TLogo.webp", "L&amp;T"),
         ("image/CompanyLogo/BajajLogo.webp", "Bajaj"), ("image/CompanyLogo/HondaLogo.webp", "Honda"),
         ("image/CompanyLogo/tvslogo.webp", "TVS"), ("image/CompanyLogo/yazakilogo.webp", "Yazaki"),
         ("image/CompanyLogo/IntasPharmalogo.jpg", "Intas Pharmaceuticals"), ("image/CompanyLogo/tanakalogo.webp", "Tanaka"),
         ("image/CompanyLogo/teamleaselogo.webp", "TeamLease"), ("image/CompanyLogo/teampluslogo.webp", "Team Plus"),
         ("image/CompanyLogo/blinkitlogo.webp", "Blinkit"), ("image/CompanyLogo/eduvantagelogo.webp", "Eduvantage"),
         ("image/CompanyLogo/skhlogo.webp", "SKH")]

# ---------------------------------------------------------------- icons (stroke icons, 24x24)
P = {
    "clock": "M12 6v6l4 2m6-2a10 10 0 11-20 0 10 10 0 0120 0z",
    "cap": "M12 14l9-5-9-5-9 5 9 5zm0 0l6.16-3.42A12.08 12.08 0 0118.6 17.4 11.95 11.95 0 0012 20.06a11.95 11.95 0 00-6.6-2.66 12.08 12.08 0 01.44-6.82L12 14z",
    "wrench": "M14.7 6.3a1 1 0 000 1.4l1.6 1.6a1 1 0 001.4 0l3.77-3.77a6 6 0 01-7.94 7.94l-6.91 6.91a2.12 2.12 0 01-3-3l6.91-6.91a6 6 0 017.94-7.94l-3.76 3.76z",
    "bolt": "M13 10V3L4 14h7v7l9-11h-7z",
    "scissors": "M6 9a3 3 0 100-6 3 3 0 000 6zm0 12a3 3 0 100-6 3 3 0 000 6zM20 4L8.12 15.88M14.47 14.48L20 20M8.12 8.12L12 12",
    "pin": "M17.66 16.66L13.41 20.9a2 2 0 01-2.83 0l-4.24-4.24a8 8 0 1111.32 0zM15 11a3 3 0 11-6 0 3 3 0 016 0z",
    "check": "M5 13l4 4L19 7",
    "briefcase": "M21 13.26A23.93 23.93 0 0112 15c-3.18 0-6.22-.62-9-1.74M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z",
    "building": "M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4",
    "phone": "M3 5a2 2 0 012-2h3.28a1 1 0 01.95.68l1.5 4.49a1 1 0 01-.5 1.21l-2.26 1.13a11.04 11.04 0 005.52 5.52l1.13-2.26a1 1 0 011.21-.5l4.49 1.5a1 1 0 01.68.95V19a2 2 0 01-2 2h-1C9.72 21 3 14.28 3 6V5z",
    "form": "M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.59a1 1 0 01.7.29l5.42 5.42a1 1 0 01.29.7V19a2 2 0 01-2 2z",
    "cash": "M17 9V7a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2m2 4h10a2 2 0 002-2v-6a2 2 0 00-2-2H9a2 2 0 00-2 2v6a2 2 0 002 2zm7-5a2 2 0 11-4 0 2 2 0 014 0z",
    "trend": "M13 7h8m0 0v8m0-8l-8 8-4-4-6 6",
    "badge": "M9 12l2 2 4-4M7.835 4.697a3.42 3.42 0 001.946-.806 3.42 3.42 0 014.438 0 3.42 3.42 0 001.946.806 3.42 3.42 0 013.138 3.138 3.42 3.42 0 00.806 1.946 3.42 3.42 0 010 4.438 3.42 3.42 0 00-.806 1.946 3.42 3.42 0 01-3.138 3.138 3.42 3.42 0 00-1.946.806 3.42 3.42 0 01-4.438 0 3.42 3.42 0 00-1.946-.806 3.42 3.42 0 01-3.138-3.138 3.42 3.42 0 00-.806-1.946 3.42 3.42 0 010-4.438 3.42 3.42 0 00.806-1.946 3.42 3.42 0 013.138-3.138z",
    "shield": "M9 12l2 2 4-4m5.62-4.02A11.96 11.96 0 0112 2.94a11.96 11.96 0 01-8.62 3.04A12.02 12.02 0 003 9c0 5.59 3.82 10.29 9 11.62 5.18-1.33 9-6.03 9-11.62 0-1.04-.13-2.05-.38-3.02z",
    "bulb": "M9.66 17h4.68M12 3v1m6.36 1.64l-.7.7M21 12h-1M4 12H3m3.34-5.66l-.7-.7m2.83 9.9a5 5 0 117.07 0l-.55.55A3.37 3.37 0 0014 18.47V19a2 2 0 11-4 0v-.53c0-.89-.36-1.75-.99-2.38l-.55-.55z",
    "cog": "M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065zM15 12a3 3 0 11-6 0 3 3 0 016 0z",
    "pencil": "M15.23 5.23l3.54 3.54m-2.04-5.04a2.5 2.5 0 113.54 3.54L6.5 21.04H3v-3.57L16.73 3.73z",
    "swatch": "M7 21a4 4 0 01-4-4V5a2 2 0 012-2h4a2 2 0 012 2v12a4 4 0 01-4 4zm0 0h12a2 2 0 002-2v-4a2 2 0 00-2-2h-2.34M11 7.34l1.66-1.66a2 2 0 012.83 0l2.83 2.83a2 2 0 010 2.83L10 19.66M7 17h.01",
    "book": "M12 6.25v13m0-13C10.83 5.48 9.25 5 7.5 5S4.17 5.48 3 6.25v13C4.17 18.48 5.75 18 7.5 18s3.33.48 4.5 1.25m0-13C13.17 5.48 14.75 5 16.5 5c1.75 0 3.33.48 4.5 1.25v13C19.83 18.48 18.25 18 16.5 18c-1.75 0-3.33.48-4.5 1.25",
    "hand": "M7 11.5V14m0-2.5v-6a1.5 1.5 0 113 0m-3 6a1.5 1.5 0 00-3 0v2a7.5 7.5 0 0015 0v-5a1.5 1.5 0 00-3 0m-6-3V11m0-5.5v-1a1.5 1.5 0 013 0v1m0 0V11m0-5.5a1.5 1.5 0 013 0v3m0 0V11",
    "magnet": "M6 3v8a6 6 0 0012 0V3h-4v8a2 2 0 01-4 0V3H6zm0 4h4m4 0h4",
    "plug": "M9 2v6m6-6v6M6 8h12v3a6 6 0 01-12 0V8zm6 9v5",
    "tower": "M12 2l-7 20m7-20l7 20M8.5 12h7M7 17h10M12 2v5",
    "eye": "M15 12a3 3 0 11-6 0 3 3 0 016 0zm-3-7C7.52 5 3.73 7.94 2.46 12 3.73 16.06 7.52 19 12 19s8.27-2.94 9.54-7C20.27 7.94 16.48 5 12 5z",
    "user": "M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z",
    "users": "M17 20h5v-2a3 3 0 00-5.36-1.86M17 20H7m10 0v-2c0-.66-.13-1.28-.36-1.86M7 20H2v-2a3 3 0 015.36-1.86M7 20v-2c0-.66.13-1.28.36-1.86m0 0a5 5 0 019.28 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z",
    "plus": "M12 4v16m8-8H4",
    "arrow": "M14 5l7 7m0 0l-7 7m7-7H3",
    "map": "M9 20l-5.45-2.72A1 1 0 013 16.38V5.62a1 1 0 011.45-.9L9 7m0 13l6-3m-6 3V7m6 10l4.55 2.28A1 1 0 0021 18.38V7.62a1 1 0 00-.55-.9L15 4m0 13V4m0 0L9 7",
}

def ic(name, cls="w-6 h-6"):
    return (f'<svg class="{cls}" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" aria-hidden="true">'
            f'<path stroke-linecap="round" stroke-linejoin="round" d="{P[name]}"/></svg>')

# ---------------------------------------------------------------- content
ELIG10 = ["Pass class 10 from any recognised board. UP Board and CBSE are treated the same.",
          "Admission is usually based on your class 10 marks, so a good percentage helps.",
          "You should have studied Science in class 10."]

T = {
"fitter.html": dict(
    word="Fitter", name="ITI Fitter Course", trade_icon="wrench", ncvt=True,
    lead="A 2-year mechanical trade approved by the NCVT, for students who have passed class 10. Learn the theory and the hands-on workshop skills behind pipe fitting, machine fitting and structural fitting.",
    hero=("image/7.webp", "Fitter trainees working on an engine in the workshop", 1021, 647),
    float1=("clock", "2 Years", "4 semesters"), float2=("cap", "Class 10 pass", "Eligibility"),
    facts=[("clock", "Duration", "2 years (4 semesters)"), ("cap", "Eligibility", "Class 10 pass"),
           ("wrench", "Trade type", "Mechanical"), ("pin", "Where", "Govind Nagar, Kanpur")],
    about_title="What is ITI Fitter?",
    about=["ITI Fitter is a trade in the mechanical branch.",
           "The syllabus covers fittings: pipe fitting, machine fitting and structural fitting are the main areas a fitter works in.",
           "Fitting is hands-on work with tools, so you need to be physically fit to do it correctly and safely.",
           "Every semester covers theory and practical work, with an exam at the end."],
    slide=("image/PPTImg/p03.webp", "Subh Sneh ITI Fitter trade slide: 2-year NCVT course and jobs for ITI Fitters", 1443, 827),
    learn_title="What you work on",
    learn=[("wrench", "Pipe fitting"), ("cog", "Machine fitting"), ("building", "Structural fitting"), ("shield", "Safe use of tools")],
    path=[("Admission", "Class 10 pass. Admission is usually based on class 10 marks."),
          ("Training", "2 years, in 4 semesters of six months. Theory plus workshop practice."),
          ("Exams", "An exam at the end of every semester."),
          ("Career", "A job or an apprenticeship after ITI.")],
    elig=ELIG10,
    jobs=["Fitter", "Mechanical fitter", "Welder", "Machine operator", "Lathe machine operator", "Technician", "Trainer", "Supervisor (with experience)"],
    govt=["Indian Railways", "Indian Oil", "Hindustan Petroleum", "NTPC", "SAIL", "GAIL", "BHEL", "BEL (Bharat Electronics)", "Defence", "Manufacturing units", "Machinery departments", "ITI instructor / trainer"],
    salary=[("14,000&ndash;20,000", "Starting salary", "per month after the course, rising after 2+ years of experience"),
            ("12,000&ndash;18,000", "Apprenticeship stipend", "per month, for students who do an apprenticeship after ITI"),
            ("18,000&ndash;28,000", "Government &amp; large companies", "per month, usual starting salary")],
    gallery=[("Gallery/gallery1/25.jpg", "Trainees doing bench work"), ("Gallery/Internships/x1.jpg", "Trainees learning on an engine"),
             ("Gallery/gallery1/13.jpg", "Trainees at a lathe machine"), ("Gallery/Internships/x5.jpg", "Engine training")],
    why=[("badge", "NCVT-approved trade", "Fitter at Subh Sneh ITI is a 2-year trade approved by the NCVT."),
         ("wrench", "Hands-on workshop", "Practical work in pipe, machine and structural fitting, with theory and an exam every semester."),
         ("briefcase", "Placement support", "Campus interviews and job fairs: Rojgar Mela 2025 brought more than 25 companies to campus."),
         ("cash", "Scholarship support", "The UP Government scholarship reimburses approximately the whole tuition fee.")],
    faq=[("Which is the best ITI for Fitter in Kanpur?", "Choose an NCVT-recognised ITI with a well-equipped workshop, experienced instructors and a placement record you can check. Subh Sneh Private ITI in Govind Nagar offers the NCVT-approved 2-year Fitter trade with workshop training, a placement cell and scholarship support. Visit the campus and compare before you decide."),
         ("How long is the ITI Fitter course?", "2 years, divided into 4 semesters of six months each, with an exam at the end of every semester."),
         ("Who can apply for ITI Fitter?", "Students who have passed class 10 from any recognised board (UP Board or CBSE). You should have studied Science in class 10. Admission is usually based on class 10 marks."),
         ("What jobs can I get after ITI Fitter?", "Fitter, mechanical fitter, welder, machine operator, lathe machine operator, technician, trainer, and supervisor after some experience. Government employers include Indian Railways, Indian Oil, NTPC, SAIL, GAIL, BHEL and BEL."),
         ("What is the salary after ITI Fitter?", f"Usually {RS}14,000&ndash;20,000 per month to start. Apprenticeships pay a stipend of {RS}12,000&ndash;18,000 per month, and government departments and large companies usually start at {RS}18,000&ndash;28,000 per month."),
         ("How do I take admission at Subh Sneh ITI?", f"Call 8840315353, fill in the online admission form, or visit us at {ADDRESS}.")]),
"electrician.html": dict(
    word="Electrician", name="ITI Electrician Course", trade_icon="bolt", ncvt=True,
    lead="A 2-year trade approved by the NCVT, for students who have passed class 10. Get practical and theoretical training in electrical work, from safety and wiring to electrical machines.",
    hero=("Gallery/Internships/x6.jpg", "Electrician trainee with an electrical test board", 672, 896),
    float1=("clock", "2 Years", "Theory + practical"), float2=("cap", "Class 10 pass", "Eligibility"),
    facts=[("clock", "Duration", "2 years"), ("cap", "Eligibility", "Class 10 pass"),
           ("bolt", "Trade type", "Electrical"), ("pin", "Where", "Govind Nagar, Kanpur")],
    about_title="What is ITI Electrician?",
    about=["ITI stands for Industrial Training Institute. The Electrician trade gives you practical and theoretical knowledge of the electrical field.",
           "It prepares you for roles such as electrician, electrical machine operator and wireman.",
           "Over two years you study professional skills, professional knowledge, engineering drawing and employability skills.",
           "Workshops and extra-curricular activities help build your confidence."],
    slide=("image/PPTImg/p04.webp", "Subh Sneh ITI Electrician trade slide: 2-year NCVT course and jobs for ITI Electricians", 1433, 817),
    learn_title="What you learn",
    learn=[("shield", "Basic safety practices"), ("bolt", "Basic electricity"), ("bulb", "Effects of electric current"), ("plug", "Wiring systems"),
           ("magnet", "Magnetism"), ("cog", "Electrical machines"), ("tower", "Transmission and distribution"), ("pencil", "Engineering drawing")],
    path=[("Admission", "Class 10 pass, with Science in class 10."),
          ("Training", "2 years of practical and theoretical training, starting with safety."),
          ("Exams", "CBT and practical exams."),
          ("Career", "A job, an apprenticeship, or CITS to become an ITI instructor.")],
    elig=ELIG10,
    jobs=["Electrician", "Wireman", "Electrical machine operator", "Technician", "Supervisor (with experience)", "ITI instructor (through CITS)"],
    govt=["Indian Railways", "Electricity departments", "Indian Oil", "Defence", "SAIL", "GAIL", "BHEL", "BEL (Bharat Electronics)", "Educational institutions", "ITI instructor / trainer"],
    salary=[("14,000&ndash;20,000", "Starting salary", "per month after the course, rising after 2+ years of experience"),
            ("12,000&ndash;18,000", "Apprenticeship stipend", "per month, for students who do an apprenticeship after ITI"),
            ("18,000&ndash;28,000", "Government &amp; large companies", "per month, usual starting salary")],
    gallery=[("Gallery/Internships/i13.jpg", "Electrical panel boards"), ("Gallery/gallery1/4.jpg", "Trainee at an electrical board"),
             ("Gallery/gallery1/12.jpg", "Lighting and wiring practice"), ("Gallery/gallery1/9.jpg", "Electrical training boards")],
    why=[("badge", "NCVT-approved trade", "Electrician at Subh Sneh ITI is a 2-year trade approved by the NCVT."),
         ("shield", "Safety first", "Training starts with basic safety practices before wiring and machines."),
         ("briefcase", "Placement support", "Campus interviews and job fairs, with recruiters such as Tata Motors, L&amp;T and Honda."),
         ("cash", "Scholarship support", "The UP Government scholarship reimburses approximately the whole tuition fee.")],
    faq=[("Which is the best ITI for Electrician in Kanpur?", "Choose an NCVT-recognised ITI with proper electrical labs, experienced instructors and a placement record you can check. Subh Sneh Private ITI in Govind Nagar offers the NCVT-approved 2-year Electrician trade, starting with safety training, plus a placement cell and scholarship support. Visit the campus and compare before you decide."),
         ("How long is the ITI Electrician course?", "2 years. The course starts with basic safety practices and moves on to electricity, wiring systems, magnetism, electrical machines, and transmission and distribution."),
         ("Who can apply for ITI Electrician?", "Students who have passed class 10 from any recognised board (UP Board or CBSE). You should have studied Science in class 10. Admission is usually based on class 10 marks."),
         ("What jobs can I get after ITI Electrician?", "Electrician, wireman, electrical machine operator, technician, and supervisor after some experience. You can also join the Craft Instructor Training Scheme (CITS) to become an ITI instructor. Government employers include Indian Railways, electricity departments, Indian Oil, SAIL, GAIL, BHEL and BEL."),
         ("What is the salary after ITI Electrician?", f"Usually {RS}14,000&ndash;20,000 per month to start. Apprenticeships pay a stipend of {RS}12,000&ndash;18,000 per month, and government departments and large companies usually start at {RS}18,000&ndash;28,000 per month."),
         ("How do I take admission at Subh Sneh ITI?", f"Call 8840315353, fill in the online admission form, or visit us at {ADDRESS}.")]),
"sewing.html": dict(
    word="Sewing Technology", name="ITI Sewing Technology Course", trade_icon="scissors", ncvt=False,
    lead="A 1-year vocational trade in cutting, sewing and stitching garments, open to students who have passed class 8. Learn to measure, cut, sew and run sewing machines to make different types of garments.",
    hero=("Gallery/Internships/w6.jpg", "Sewing Technology trainees at sewing machines", 640, 480),
    float1=("clock", "1 Year", "Vocational course"), float2=("cap", "Class 8 pass", "Eligibility"),
    facts=[("clock", "Duration", "1 year"), ("cap", "Eligibility", "Class 8 pass"),
           ("scissors", "Course type", "ITI vocational training"), ("pin", "Where", "Govind Nagar, Kanpur")],
    about_title="What is ITI Sewing Technology?",
    about=["Sewing Technology is a one-year course under India's national vocational training system.",
           "It has 3 modules: basic operations, garment construction and special techniques.",
           "You learn cutting and sewing in theory classes and in practical classes.",
           "The aim is to make you a skilled professional who can measure, cut, sew, operate the right machines and make different types of dresses."],
    slide=("image/PPTImg/p05.webp", "Subh Sneh ITI Sewing Technology trade slide: 1-year course and jobs", 1440, 817),
    learn_title="Syllabus",
    learn=[("book", "Trade theory"), ("hand", "Trade practical"), ("wrench", "Tools and equipment"), ("cog", "Sewing machinery"),
           ("swatch", "Fibres and fabrics"), ("scissors", "Trimming materials and accessories"), ("eye", "Quality criteria"),
           ("swatch", "Colour schemes"), ("user", "Anatomy of the human figure"), ("pencil", "Sewing techniques")],
    path=[("Admission", "Class 8 pass."),
          ("Training", "1 year: basic operations, garment construction and special techniques."),
          ("Exams", "CBT and practical exams."),
          ("Career", "A job or an apprenticeship after ITI.")],
    elig=["Pass class 8 from any recognised board.", "The course is open to all students who meet the eligibility."],
    jobs=["Tailor / dressmaker", "Sewing room assistant", "Pattern cutter", "Dress designer", "Fashion designer", "Fabric designer", "Fabric machine operator", "Technician", "Trainer / teacher", "Supervisor (with experience)"],
    govt=["Indian Railways", "Defence", "Manufacturing units", "ITI instructor / trainer"],
    salary=[("12,000&ndash;16,000", "Starting salary", "per month after the course, rising after a year or more of experience"),
            ("9,000&ndash;12,000", "Apprenticeship stipend", "per month, for students who do an apprenticeship after ITI"),
            ("14,000&ndash;18,000", "Government &amp; large companies", "per month, usual starting salary")],
    gallery=[("image/9.webp", "Sewing machine room"), ("image/10.avif", "Sewing Technology class"),
             ("Gallery/gallery1/16.jpg", "Sewing lab"), ("Gallery/Internships/w6.jpg", "Trainees stitching garments")],
    why=[("scissors", "Practical sewing training", "Training on sewing machines in measuring, cutting, sewing and stitching garments."),
         ("cap", "Open after class 8", "You can join Sewing Technology after passing class 8."),
         ("badge", "Apprenticeship support", "In August 2016, apprenticeship forms were applied for 100% of our Sewing Technology pass-outs."),
         ("cash", "Scholarship support", "The UP Government scholarship reimburses approximately the whole tuition fee.")],
    faq=[("Which is the best ITI for Sewing Technology in Kanpur?", "Choose a recognised ITI with a working sewing lab, experienced instructors and apprenticeship support. Subh Sneh Private ITI in Govind Nagar offers the 1-year Sewing Technology trade for class 8 pass students, with practical training on sewing machines, apprenticeship support and scholarship help."),
         ("How long is the ITI Sewing Technology course?", "1 year. It has 3 modules: basic operations, garment construction and special techniques."),
         ("Who can apply for ITI Sewing Technology?", "Students who have passed class 8 from any recognised board."),
         ("What jobs can I get after ITI Sewing Technology?", "Tailor or dressmaker, sewing room assistant, pattern cutter, dress designer, fabric machine operator, technician, trainer or teacher, and supervisor after some experience."),
         ("What is the salary after ITI Sewing Technology?", f"Usually {RS}12,000&ndash;16,000 per month to start. Apprenticeships pay a stipend of {RS}9,000&ndash;12,000 per month, and government departments and large companies usually start at {RS}14,000&ndash;18,000 per month."),
         ("How do I take admission at Subh Sneh ITI?", f"Call 8840315353, fill in the online admission form, or visit us at {ADDRESS}.")]),
}
# the eligibility line above for sewing must not add claims; keep only what the old page said
T["sewing.html"]["elig"] = ["Pass class 8 from any recognised board."]

OTHER = {"fitter.html": ("ITI Fitter", "2 years &middot; class 10 pass", "image/7.webp"),
         "electrician.html": ("ITI Electrician", "2 years &middot; class 10 pass", "Gallery/Internships/x6.jpg"),
         "sewing.html": ("ITI Sewing Technology", "1 year &middot; class 8 pass", "Gallery/Internships/w6.jpg"),
         "copa.html": ("ITI COPA (Computer)", "1 year &middot; computer trade", "Gallery/gallery2/17.jpg")}

JS = """<script>
(function () {
    // Local preview: links to "/" mean the site root on the live server, but the disk or server root when the
    // files are opened directly or from a sub-folder. Point them at this site's index.html in that case only.
    var fav = document.querySelector('link[rel="shortcut icon"]');
    if (!fav || !window.URL) return;
    var root = new URL(fav.getAttribute('href'), location.href).href.replace(/favicon\\.ico$/, '');
    if (location.protocol !== 'file:' && new URL(root).pathname === '/') return;
    var home = root + (location.protocol === 'file:' ? 'index.html' : '');
    Array.prototype.forEach.call(document.querySelectorAll('a[href="/"]'), function (a) { a.setAttribute('href', home); });
})();
document.getElementById('mobile-menu-btn').addEventListener('click', function () {
    var m = document.getElementById('mobile-menu'); m.classList.toggle('hidden');
    this.setAttribute('aria-expanded', String(!m.classList.contains('hidden')));
});
(function () {
    var items = document.querySelectorAll('.reveal');
    if (!('IntersectionObserver' in window)) { items.forEach(function (el) { el.classList.add('is-visible'); }); return; }
    var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-visible'); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el) { io.observe(el); });
})();
</script>"""

def eyebrow(text, dark=False):
    c = "text-yellow-300" if dark else "text-red-600"
    return f'<p class="{c} uppercase tracking-[0.2em] text-xs md:text-sm font-bold mb-2">{text}</p>'

import csv
_SEATS = {}
_sp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "seats.csv")
if os.path.exists(_sp):
    with open(_sp, encoding="utf-8-sig", newline="") as _fh:
        for _r in csv.DictReader(_fh):
            if (_r.get("trade") or "").strip() and (_r.get("seats") or "").strip():
                _SEATS[_r["trade"].strip()] = (_r["seats"].strip(), (_r.get("units") or "").strip())


# ---------------------------------------------------------------- search: course facts and tighter descriptions
COURSE = {"fitter.html": ("P2Y", "Class 10 pass with Science", "National Trade Certificate (NCVT)"),
          "electrician.html": ("P2Y", "Class 10 pass with Science", "National Trade Certificate (NCVT)"),
          "sewing.html": ("P1Y", "Class 8 pass", "ITI trade certificate")}
TRADE_DESC = {
    "fitter.html": "ITI Fitter course in Govind Nagar, Kanpur: 2 years after class 10, NCVT, 60 seats. Syllabus, eligibility, jobs, apprenticeship and salary. Call 8840315353.",
    "electrician.html": "ITI Electrician course in Govind Nagar, Kanpur: 2 years after class 10, NCVT, 40 seats. Syllabus, eligibility, jobs and salary. Call 8840315353.",
    "sewing.html": "Sewing Technology ITI course in Govind Nagar, Kanpur: 1 year after class 8, 40 seats. Syllabus, eligibility, jobs and salary. Call 8840315353.",
}


def build(rel, t):
    t = dict(t)  # never mutate the shared definitions
    t["faq"] = t["faq"][:1] + [(f"Can girls join ITI {t['word']} at Subh Sneh ITI?", "Yes. All trades at Subh Sneh ITI, Fitter, Electrician, Sewing Technology and COPA, are open to girls and boys.")] + t["faq"][1:]
    t["path"] = [(t["path"][0][0], t["path"][0][1] + " Admission 2027-28: June to 28 August 2027.")] + t["path"][1:]
    src = open(os.path.join(SITE, rel), encoding="utf-8").read()
    title = re.search(r"(?s)<title>(.*?)</title>", src).group(1)
    desc = TRADE_DESC.get(rel) or re.search(r'<meta name="description" content="([^"]*)"', src).group(1)
    ads = re.search(r'<script data-ad-client="[^"]+" async src="https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js"></script>', src)
    ads = ads.group(0) if ads else ""
    url = BASE + rel
    schema = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
                  {"@type": "ListItem", "position": 2, "name": t["name"], "item": url}]},
              {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                  {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"&[a-z#0-9]+;", lambda m: {"&#8377;": "Rs ", "&ndash;": "-", "&amp;": "&"}.get(m.group(0), ""), a)}}
                  for q, a in t["faq"]]}]
    dur, prereq, cred = COURSE[rel]
    schema.append(course_schema(rel, t["name"], _html.unescape(re.sub(r"<[^>]+>", "", t["lead"])), dur, prereq, cred,
                                [_html.unescape(x[1]) for x in t["learn"]]))
    h_src, h_alt, h_w, h_h = t["hero"]
    s_src, s_alt, s_w, s_h = t["slide"]
    word = t["word"]
    if word in _SEATS:
        seats, units = _SEATS[word]
        t["facts"] = t["facts"][:3] + [("users", "Seats", f"{seats} seats" + (f" ({units} units)" if units and units != "1" else ""))]

    badges = '<span class="inline-flex items-center gap-2 bg-white/10 border border-white/20 backdrop-blur px-3 py-1 rounded-full text-sm font-semibold"><span class="w-2 h-2 rounded-full bg-green-400 animate-pulse"></span>Admission 2027-28: June &ndash; 28 Aug</span>'
    if t["ncvt"]:
        badges += f'<span class="inline-flex items-center gap-1.5 bg-white/10 border border-white/20 backdrop-blur px-3 py-1 rounded-full text-sm font-semibold">{ic("badge", "w-4 h-4 text-yellow-300")}NCVT approved</span>'
    badges += f'<span class="inline-flex items-center gap-1.5 bg-white/10 border border-white/20 backdrop-blur px-3 py-1 rounded-full text-sm font-semibold">{ic("users", "w-4 h-4 text-yellow-300")}Open to girls &amp; boys</span>'

    f1i, f1a, f1b = t["float1"]; f2i, f2a, f2b = t["float2"]
    hero = f"""
<section class="relative overflow-hidden text-white">
    <div class="absolute inset-x-0 top-0 bottom-2 bg-gradient-to-br from-blue-950 via-blue-900 to-blue-700" aria-hidden="true"></div>
    <div class="absolute inset-x-0 top-0 bottom-2 hero-pattern" aria-hidden="true"></div>
    <div class="absolute -top-24 -right-24 w-96 h-96 bg-red-500/30 rounded-full blur-3xl" aria-hidden="true"></div>
    <div class="absolute -bottom-40 -left-24 w-[28rem] h-[28rem] bg-sky-400/20 rounded-full blur-3xl" aria-hidden="true"></div>
    <div class="relative container mx-auto px-4 pt-8 pb-28 md:pt-14 md:pb-40 grid lg:grid-cols-2 gap-12 items-center">
        <div>
            <nav aria-label="Breadcrumb" class="text-sm text-blue-200 mb-5 hero-in">
                <a href="/" class="inline-block py-1 px-1 -mx-1 hover:text-white transition">Home</a> <span class="mx-1">&rsaquo;</span> Trades <span class="mx-1">&rsaquo;</span> <span class="text-white font-semibold">{word}</span>
            </nav>
            <div class="flex flex-wrap gap-2 hero-in">{badges}</div>
            <h1 class="text-4xl md:text-6xl font-extrabold leading-tight mt-5 mb-5 hero-in hero-in-2">ITI <span class="text-gradient">{word}</span> Course in Kanpur</h1>
            <p class="text-lg md:text-xl text-blue-100 leading-relaxed mb-8 max-w-xl hero-in hero-in-3">{t["lead"]}</p>
            <div class="flex flex-wrap gap-3 hero-in hero-in-4">
                <a href="{FORM}?trade={rel[:-5]}" class="btn-shine inline-flex items-center gap-2 bg-red-600 hover:bg-red-500 text-white font-bold px-6 py-3.5 rounded-xl shadow-lg shadow-red-900/40 hover:-translate-y-0.5 transition">{ic("form", "w-5 h-5")}Apply online</a>
                <a href="tel:+918840315353" class="inline-flex items-center gap-2 bg-white text-blue-900 font-bold px-6 py-3.5 rounded-xl shadow-lg hover:bg-blue-50 hover:-translate-y-0.5 transition">{ic("phone", "w-5 h-5")}Call 8840315353</a>
            </div>
            <p class="flex items-start gap-2 text-blue-200 text-sm mt-6 hero-in hero-in-4">{ic("pin", "w-5 h-5 flex-shrink-0")}<span>Subh Sneh Private ITI, {ADDRESS}</span></p>
        </div>
        <div class="relative max-w-lg mx-auto w-full hero-in hero-in-3">
            <div class="absolute -inset-3 bg-gradient-to-tr from-red-500 to-yellow-400 rounded-3xl rotate-3 opacity-80" aria-hidden="true"></div>
            <div class="relative rounded-3xl overflow-hidden shadow-2xl ring-4 ring-white/20">
                <img src="{h_src}" alt="{h_alt}" width="{h_w}" height="{h_h}" fetchpriority="high" class="w-full h-72 md:h-[26rem] object-cover">
                <div class="absolute inset-0 bg-gradient-to-t from-blue-950/50 via-transparent to-transparent" aria-hidden="true"></div>
            </div>
            <div class="absolute -bottom-6 -left-3 md:-left-8 bg-white text-gray-900 rounded-2xl shadow-2xl px-4 py-3 flex items-center gap-3 animate-float">
                <span class="w-11 h-11 rounded-xl bg-blue-900 text-white flex items-center justify-center">{ic(f1i)}</span>
                <span><span class="block font-extrabold text-lg leading-tight">{f1a}</span><span class="block text-xs text-gray-500">{f1b}</span></span>
            </div>
            <div class="absolute -top-5 -right-2 md:-right-6 bg-red-600 text-white rounded-2xl shadow-2xl px-4 py-3 flex items-center gap-3 animate-float-slow">
                <span class="w-11 h-11 rounded-xl bg-white/20 flex items-center justify-center">{ic(f2i)}</span>
                <span><span class="block font-extrabold text-lg leading-tight">{f2a}</span><span class="block text-xs text-white">{f2b}</span></span>
            </div>
        </div>
    </div>
    <svg class="absolute -bottom-px left-0 w-full h-12 md:h-20 text-gray-50" viewBox="0 0 1440 80" preserveAspectRatio="none" aria-hidden="true"><path fill="currentColor" d="M0,48 C240,84 480,84 720,58 C960,32 1200,14 1440,38 L1440,80 L0,80 Z"/></svg>
</section>"""

    facts = "".join(f"""
            <div class="reveal reveal-d{min(i, 3)} group bg-white rounded-2xl shadow-xl p-5 border-b-4 border-red-600 hover:-translate-y-1 hover:shadow-2xl transition duration-300">
                <span class="w-12 h-12 rounded-xl bg-gradient-to-br from-blue-600 to-blue-900 text-white flex items-center justify-center mb-3 group-hover:from-red-500 group-hover:to-red-700 transition">{ic(icon)}</span>
                <p class="text-xs uppercase tracking-wider text-gray-500 mb-1">{label}</p>
                <p class="font-bold text-blue-900 text-lg leading-snug">{value}</p>
            </div>""" for i, (icon, label, value) in enumerate(t["facts"]))

    about_items = "".join(f'<li class="flex gap-3"><span class="mt-1 w-6 h-6 flex-shrink-0 rounded-full bg-green-100 text-green-700 flex items-center justify-center">{ic("check", "w-4 h-4")}</span><span>{x}</span></li>' for x in t["about"])
    elig_items = "".join(f'<li class="flex gap-3"><span class="mt-1 w-6 h-6 flex-shrink-0 rounded-full bg-blue-100 text-blue-700 flex items-center justify-center">{ic("check", "w-4 h-4")}</span><span>{x}</span></li>' for x in t["elig"])

    n = len(t["learn"])
    cols = "sm:grid-cols-2 lg:grid-cols-4" if n % 4 == 0 else "sm:grid-cols-2 lg:grid-cols-5"
    learn = "".join(f"""
                <div class="reveal reveal-d{i % 4} group relative overflow-hidden rounded-2xl border border-gray-100 bg-gradient-to-b from-white to-blue-50/60 p-4 md:p-6 hover:shadow-xl hover:-translate-y-1 hover:border-blue-200 transition duration-300">
                    <span class="absolute -right-1 -top-3 text-7xl font-extrabold text-blue-900/5 group-hover:text-red-600/10 transition select-none" aria-hidden="true">{i + 1:02d}</span>
                    <span class="relative w-14 h-14 rounded-2xl bg-blue-100 text-blue-800 flex items-center justify-center mb-4 group-hover:bg-red-600 group-hover:text-white group-hover:rotate-6 transition duration-300">{ic(icon)}</span>
                    <p class="relative font-bold text-gray-900 text-base md:text-lg leading-snug">{label}</p>
                    <span class="relative block w-10 h-1 rounded-full bg-red-600 mt-3 group-hover:w-16 transition-all duration-300" aria-hidden="true"></span>
                </div>""" for i, (icon, label) in enumerate(t["learn"]))

    path = "".join(f"""
                <li class="reveal reveal-d{i} relative flex md:block items-start gap-4 text-left md:text-center bg-white md:bg-transparent rounded-2xl p-4 md:p-0 shadow md:shadow-none">
                    <span class="relative z-10 flex-shrink-0 md:mx-auto md:mb-4 w-12 h-12 md:w-14 md:h-14 rounded-full bg-gradient-to-br from-blue-700 to-blue-950 text-white text-xl font-extrabold flex items-center justify-center ring-8 ring-gray-50 shadow-lg">{i + 1}</span>
                    <span class="block"><span class="block font-extrabold text-blue-900 text-xl mb-1">{h}</span><span class="block text-gray-600">{d}</span></span>
                </li>""" for i, (h, d) in enumerate(t["path"]))

    jobs = "".join(f'<li class="flex items-center gap-2 bg-white rounded-xl border border-gray-100 shadow-sm px-3 md:px-4 py-3 text-sm md:text-base font-semibold text-gray-800 hover:border-blue-300 hover:shadow-md transition"><span class="text-blue-700 flex-shrink-0">{ic("briefcase", "w-5 h-5")}</span>{j}</li>' for j in t["jobs"])
    govt = "".join(f'<li class="flex items-center gap-2 bg-white rounded-xl border border-gray-100 shadow-sm px-3 md:px-4 py-3 text-sm md:text-base font-semibold text-gray-800 hover:border-red-300 hover:shadow-md transition"><span class="text-red-600 flex-shrink-0">{ic("building", "w-5 h-5")}</span>{g}</li>' for g in t["govt"])

    why = "".join(f"""
                <div class="reveal reveal-d{i % 4} group bg-white rounded-2xl border border-gray-100 p-6 shadow-sm hover:shadow-xl hover:-translate-y-1 transition duration-300">
                    <span class="w-12 h-12 rounded-xl bg-gradient-to-br from-blue-600 to-blue-900 text-white flex items-center justify-center mb-4 group-hover:from-red-500 group-hover:to-red-700 transition">{ic(icon)}</span>
                    <h3 class="font-extrabold text-gray-900 text-lg mb-1">{title}</h3><p class="text-gray-600">{text}</p>
                </div>""" for i, (icon, title, text) in enumerate(t["why"]))
    salary = "".join(f"""
                <div class="reveal reveal-d{i} bg-white/10 backdrop-blur border border-white/20 rounded-2xl p-7 hover:bg-white/15 hover:-translate-y-1 transition duration-300">
                    <span class="w-12 h-12 rounded-xl bg-yellow-300 text-blue-950 flex items-center justify-center mb-4">{ic(icon)}</span>
                    <p class="text-sm uppercase tracking-wider text-blue-100 mb-1">{label}</p>
                    <p class="text-3xl md:text-4xl font-extrabold text-yellow-300 mb-2">{RS}{amount}</p>
                    <p class="text-blue-100 text-sm">{note}</p>
                </div>""" for i, ((amount, label, note), icon) in enumerate(zip(t["salary"], ["cash", "badge", "trend"])))

    gallery = "".join(f"""
                <figure class="reveal reveal-d{i} group relative overflow-hidden rounded-2xl shadow-lg aspect-[4/3] bg-gray-200">
                    <img src="{g}" alt="{cap}" loading="lazy" class="w-full h-full object-cover group-hover:scale-110 transition duration-700">
                    <figcaption class="absolute inset-x-0 bottom-0 bg-gradient-to-t from-black/75 to-transparent text-white text-sm font-semibold px-4 pt-10 pb-3 md:translate-y-full md:group-hover:translate-y-0 transition duration-300">{cap}</figcaption>
                </figure>""" for i, (g, cap) in enumerate(t["gallery"]))

    logos = "".join(f'<li class="flex-shrink-0 flex items-center justify-center h-16 w-36 px-3 bg-white rounded-xl border border-gray-100 shadow-sm"><img src="{s}" alt="{a}" loading="lazy" class="max-h-10 max-w-full object-contain hover:scale-110 transition duration-300"></li>' for s, a in LOGOS)
    logos_dup = logos.replace('alt="', 'aria-hidden="true" alt="')  # second copy only feeds the seamless loop

    faq = "".join(f"""
                <details class="reveal group bg-white rounded-2xl shadow-sm border border-gray-100 p-5 md:p-6 open:shadow-lg open:border-blue-200 transition"{' open' if i == 0 else ''}>
                    <summary class="flex items-center justify-between gap-4 cursor-pointer font-bold text-lg text-gray-900">
                        <span>{q}</span>
                        <span class="flex-shrink-0 w-9 h-9 rounded-full bg-blue-50 text-blue-800 flex items-center justify-center group-open:rotate-45 group-open:bg-red-600 group-open:text-white transition">{ic("plus", "w-5 h-5")}</span>
                    </summary>
                    <p class="mt-3 text-gray-700 leading-relaxed">{a}</p>
                </details>""" for i, (q, a) in enumerate(t["faq"]))

    others = "".join(f"""
                <a href="{o}" class="reveal group flex items-center gap-4 bg-white rounded-2xl shadow-md hover:shadow-xl p-3 pr-5 hover:-translate-y-1 transition duration-300">
                    <span class="w-28 h-20 flex-shrink-0 overflow-hidden rounded-xl"><img src="{img}" alt="" loading="lazy" class="w-full h-full object-cover group-hover:scale-110 transition duration-500"></span>
                    <span class="flex-1"><span class="block text-lg font-extrabold text-blue-900">{nm}</span><span class="block text-sm text-gray-600">{d}</span></span>
                    <span class="text-red-600 group-hover:translate-x-1 transition">{ic("arrow")}</span>
                </a>""" for o, (nm, d, img) in OTHER.items() if o != rel)
    others += f"""
                <a href="{rel.replace('.html', '-hindi.html')}" lang="hi" class="reveal group flex items-center gap-4 bg-white rounded-2xl shadow-md hover:shadow-xl p-3 pr-5 hover:-translate-y-1 transition duration-300">
                    <span class="w-28 h-20 flex-shrink-0 rounded-xl bg-gradient-to-br from-red-500 to-red-700 text-white flex items-center justify-center text-2xl font-extrabold">हिंदी</span>
                    <span class="flex-1"><span class="block text-lg font-extrabold text-blue-900">हिंदी में पढ़ें</span><span class="block text-sm text-gray-600">यह जानकारी हिंदी में</span></span>
                    <span class="text-red-600 group-hover:translate-x-1 transition">{ic("arrow")}</span>
                </a>"""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{url}">
<link rel="alternate" hreflang="hi" href="https://subhsnehiti.com/{rel.replace('.html', '-hindi.html')}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Subh Sneh Private ITI">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">{head_meta("en", og_image_for(SITE, h_src))}
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#172554">
<link rel="shortcut icon" href="favicon.ico">
<link rel="icon" type="image/png" sizes="48x48" href="image/icon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="image/icon-192.png">
<link rel="apple-touch-icon" href="image/icon-180.png">
<script>document.documentElement.classList.add('js');</script>
{ads}
<script type="application/ld+json">
{json.dumps(schema, indent=2)}
</script>
    {style}
    <link rel="stylesheet" href="all/site.css?v={CSS_VERSION}">
</head>
<body class="bg-gray-50 text-gray-800 antialiased pb-16 lg:pb-0">

{set_lang_switch(header, rel, "en")}

<main>
{hero}

    <!-- Quick facts -->
    <section class="relative z-10 -mt-16 md:-mt-24 container mx-auto px-4">
        <div class="grid grid-cols-2 lg:grid-cols-4 gap-4 md:gap-6">{facts}
        </div>
    </section>

    <!-- About the trade -->
    <section class="container mx-auto px-4 py-16 md:py-24 grid lg:grid-cols-2 gap-12 items-center">
        <div class="reveal">
            {eyebrow("About the trade")}
            <h2 class="text-3xl md:text-4xl font-extrabold text-gray-900 mb-6">{t["about_title"]}</h2>
            <ul class="space-y-4 text-lg text-gray-700">{about_items}</ul>
        </div>
        <div class="reveal reveal-d2 relative">
            <div class="absolute -inset-2 md:-inset-5 bg-gradient-to-br from-blue-100 to-red-100 rounded-3xl -rotate-1 md:-rotate-2" aria-hidden="true"></div>
            <img src="{s_src}" alt="{s_alt}" width="{s_w}" height="{s_h}" loading="lazy" class="relative w-full h-auto rounded-2xl shadow-2xl">
        </div>
    </section>

    <!-- What you learn -->
    <section class="bg-white py-16 md:py-24">
        <div class="container mx-auto px-4">
            <div class="text-center max-w-2xl mx-auto mb-12 reveal">
                {eyebrow("Inside the course")}
                <h2 class="text-3xl md:text-4xl font-extrabold text-gray-900">{t["learn_title"]}</h2>
            </div>
            <div class="grid grid-cols-2 {cols} gap-3 md:gap-5">{learn}
            </div>
        </div>
    </section>

    <!-- Path -->
    <section class="py-16 md:py-24">
        <div class="container mx-auto px-4">
            <div class="text-center max-w-2xl mx-auto mb-12 reveal">
                {eyebrow("Step by step")}
                <h2 class="text-3xl md:text-4xl font-extrabold text-gray-900">Your path at Subh Sneh ITI</h2>
            </div>
            <div class="relative">
                <div class="hidden md:block absolute top-7 left-[12%] right-[12%] h-1 rounded-full bg-gradient-to-r from-blue-300 via-red-300 to-blue-300" aria-hidden="true"></div>
                <ol class="relative grid md:grid-cols-4 gap-3 md:gap-8">{path}
                </ol>
            </div>
            <div class="reveal max-w-3xl mx-auto mt-14 bg-white rounded-2xl shadow-lg border-l-8 border-blue-700 p-6 md:p-8">
                <h3 class="text-2xl font-extrabold text-gray-900 mb-4">Who can apply</h3>
                <ul class="space-y-3 text-lg text-gray-700">{elig_items}</ul>
            </div>
        </div>
    </section>

    <!-- Careers -->
    <section class="bg-white py-16 md:py-24">
        <div class="container mx-auto px-4">
            <div class="text-center max-w-2xl mx-auto mb-12 reveal">
                {eyebrow("Careers")}
                <h2 class="text-3xl md:text-4xl font-extrabold text-gray-900">Jobs after ITI {word}</h2>
            </div>
            <div class="grid lg:grid-cols-2 gap-10">
                <div class="reveal">
                    <h3 class="flex items-center gap-2 text-xl font-extrabold text-blue-900 mb-4">{ic("briefcase")}Job roles</h3>
                    <ul class="grid grid-cols-2 gap-2 md:gap-3">{jobs}</ul>
                </div>
                <div class="reveal reveal-d2">
                    <h3 class="flex items-center gap-2 text-xl font-extrabold text-red-700 mb-4">{ic("building")}Government sectors</h3>
                    <ul class="grid grid-cols-2 gap-2 md:gap-3">{govt}</ul>
                </div>
            </div>
        </div>
    </section>

    <!-- Why here -->
    <section class="py-16 md:py-24">
        <div class="container mx-auto px-4">
            <div class="text-center max-w-2xl mx-auto mb-12 reveal">
                {eyebrow("Why Subh Sneh ITI")}
                <h2 class="text-3xl md:text-4xl font-extrabold text-gray-900">Why study ITI {word} at Subh Sneh ITI, Kanpur</h2>
            </div>
            <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-5">{why}
            </div>
        </div>
    </section>

    <!-- Salary -->
    <section class="relative overflow-hidden bg-gradient-to-br from-blue-950 via-blue-900 to-blue-800 text-white py-16 md:py-24">
        <div class="absolute inset-0 hero-pattern" aria-hidden="true"></div>
        <div class="absolute -top-32 right-0 w-96 h-96 bg-red-500/20 rounded-full blur-3xl" aria-hidden="true"></div>
        <div class="relative container mx-auto px-4">
            <div class="text-center max-w-2xl mx-auto mb-12 reveal">
                {eyebrow("Earnings", dark=True)}
                <h2 class="text-3xl md:text-4xl font-extrabold">Salary after ITI {word}</h2>
            </div>
            <div class="grid md:grid-cols-3 gap-6">{salary}
            </div>
            <p class="text-center text-blue-200 text-sm mt-8">Figures are typical ranges and vary by employer.</p>
        </div>
    </section>

    <!-- Photos -->
    <section class="py-16 md:py-24">
        <div class="container mx-auto px-4">
            <div class="flex flex-wrap items-end justify-between gap-4 mb-10 reveal">
                <div>
                    {eyebrow("Campus life")}
                    <h2 class="text-3xl md:text-4xl font-extrabold text-gray-900">Training in action</h2>
                </div>
                <a href="Gallery/gallery2.html" class="inline-flex items-center gap-2 font-bold text-blue-800 hover:text-red-600 transition">See the full gallery {ic("arrow", "w-5 h-5")}</a>
            </div>
            <div class="grid grid-cols-2 md:grid-cols-4 gap-4">{gallery}
            </div>
        </div>
    </section>

    <!-- Recruiters -->
    <section class="bg-white py-14 md:py-16">
        <div class="container mx-auto px-4 text-center mb-8 reveal">
            {eyebrow("Placements")}
            <h2 class="text-2xl md:text-3xl font-extrabold text-gray-900">Companies where our trainees are placed</h2>
        </div>
        <div class="marquee overflow-hidden">
            <ul class="marquee-track flex gap-5 py-2">{logos}{logos_dup}</ul>
        </div>
        <p class="text-center mt-8"><a href="ins_placement.html" class="inline-flex items-center gap-2 font-bold text-blue-800 hover:text-red-600 transition">Placement details {ic("arrow", "w-5 h-5")}</a></p>
    </section>

    <!-- FAQ -->
    <section class="py-16 md:py-24">
        <div class="container mx-auto px-4 max-w-3xl">
            <div class="text-center mb-10 reveal">
                {eyebrow("Questions")}
                <h2 class="text-3xl md:text-4xl font-extrabold text-gray-900">Frequently asked questions</h2>
            </div>
            <div class="space-y-4">{faq}
            </div>
        </div>
    </section>

    <!-- Call to action -->
    <section class="container mx-auto px-4 pb-16 md:pb-24">
        <div class="reveal relative overflow-hidden rounded-3xl bg-gradient-to-r from-red-600 via-red-600 to-red-700 text-white p-8 md:p-14 shadow-2xl">
            <div class="absolute -right-16 -top-16 w-72 h-72 rounded-full bg-white/10" aria-hidden="true"></div>
            <div class="absolute right-24 -bottom-24 w-56 h-56 rounded-full bg-yellow-300/20" aria-hidden="true"></div>
            <div class="relative grid lg:grid-cols-3 gap-8 items-center">
                <div class="lg:col-span-2">
                    <h2 class="text-3xl md:text-4xl font-extrabold mb-3">Start your career as an ITI {word}</h2>
                    <p class="text-white text-lg flex items-start gap-2">{ic("pin", "w-6 h-6 flex-shrink-0")}<span>Visit us at {ADDRESS}, or call 8840315353, 7668045002 or 6388880489.</span></p>
                </div>
                <div class="flex flex-col sm:flex-row lg:flex-col gap-3">
                    <a href="{FORM}?trade={rel[:-5]}" class="btn-shine inline-flex items-center justify-center gap-2 bg-white text-red-700 font-extrabold px-6 py-3.5 rounded-xl shadow-lg hover:-translate-y-0.5 transition">{ic("form", "w-5 h-5")}Apply online</a>
                    <a href="tel:+918840315353" class="inline-flex items-center justify-center gap-2 bg-blue-950 text-white font-bold px-6 py-3.5 rounded-xl shadow-lg hover:bg-blue-900 hover:-translate-y-0.5 transition">{ic("phone", "w-5 h-5")}Call 8840315353</a>
                    <a href="{MAPS}" target="_blank" rel="noopener" class="inline-flex items-center justify-center gap-2 border-2 border-white/70 text-white font-bold px-6 py-3 rounded-xl hover:bg-white/10 transition">{ic("map", "w-5 h-5")}Get directions</a>
                </div>
            </div>
        </div>
    </section>

    <!-- Other trades -->
    <section class="container mx-auto px-4 pb-16 md:pb-24">
        <h2 class="text-2xl md:text-3xl font-extrabold text-gray-900 mb-6 reveal">Other trades at Subh Sneh ITI</h2>
        <div class="grid md:grid-cols-2 gap-5">{others}
        </div>
    </section>
</main>

{footer}

<!-- Sticky call / apply bar on phones -->
{contact_bar()}

{JS}
</body>
</html>
"""

for rel, t in T.items():
    page = build(rel, t)
    open(os.path.join(SITE, rel), "w", encoding="utf-8").write(page)
    print(f"built {rel}: {len(page) // 1024} KB")
