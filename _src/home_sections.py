"""Homepage body (index.html) between the hero slider and the footer.

Run from the site folder:  python3 -I _src/home_sections.py .
Everything between <!-- home:start --> and <!-- home:end --> is rebuilt in the order of ORDER below.
One hand-written section is kept from index.html and moved into place: Messages from leadership (id="leadership",
only its heading is restyled). Campus events are listed in HOME_EVENTS below. Student success stories come from
data/success-stories.csv (hidden while it is empty). The callback <form> and the company logos are also taken
from the current page, so edit those in index.html.
The notice board is also filled live from data/notices.csv by all/data-sections.js; the copy written here is for
visitors without JavaScript and for Google.
"""
import csv, datetime, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitekit import FORM, ic, faq, faq_schema, eyebrow, wa_url, wa_icon, esc, ORG_SCHEMA, WEBSITE_SCHEMA, route_map_figure, google_map_card  # noqa: E402

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
START, END = "<!-- home:start -->", "<!-- home:end -->"
KEEP = ("leadership",)
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
TAG_STYLE = {"admission": "bg-red-50 text-red-700", "placement": "bg-green-50 text-green-800", "scholarship": "bg-amber-50 text-amber-800",
             "exam": "bg-blue-50 text-blue-800", "result": "bg-purple-50 text-purple-800", "event": "bg-sky-50 text-sky-800"}


# ------------------------------------------------------------------ shared: horizontal scroller with arrows
def arrows(label, dark=False):
    c = ("bg-white/10 border-white/25 text-white hover:bg-red-600 hover:border-red-600" if dark
         else "bg-white border-gray-200 text-blue-900 shadow-sm hover:bg-blue-800 hover:text-white hover:border-blue-800")
    b = f"w-10 h-10 md:w-11 md:h-11 rounded-full border flex items-center justify-center transition disabled:opacity-30 disabled:cursor-default disabled:pointer-events-none {c}"
    return (f'<div class="flex gap-2 flex-shrink-0" data-arrows>'
            f'<button type="button" class="{b}" data-prev aria-label="Previous {label}">{ic("left", "w-5 h-5")}</button>'
            f'<button type="button" class="{b}" data-next aria-label="Next {label}">{ic("right", "w-5 h-5")}</button></div>')


def track(cards, fade):
    """fade: the section background colour class, used for the edge fades that hint at more content."""
    return (f'<div class="relative">'
            f'<div class="pointer-events-none absolute inset-y-0 left-0 w-8 md:w-14 z-10 bg-gradient-to-r {fade} to-transparent opacity-0 transition-opacity" data-fade-l aria-hidden="true"></div>'
            f'<div class="pointer-events-none absolute inset-y-0 right-0 w-8 md:w-14 z-10 bg-gradient-to-l {fade} to-transparent transition-opacity" data-fade-r aria-hidden="true"></div>'
            f'<div class="relative flex gap-4 md:gap-5 overflow-x-auto snap-x snap-mandatory hide-scrollbar pb-3 pt-1" data-track tabindex="0">{cards}</div></div>')


def head_row(eb, title, sub, label, dark=False, h="h2"):
    sub_html = f'<p class="{"text-blue-100" if dark else "text-gray-600"} mt-2 max-w-2xl">{sub}</p>' if sub else ""
    return (f'<div class="flex items-end justify-between gap-4 mb-6 md:mb-8 reveal"><div>{eyebrow(eb, dark)}'
            f'<{h} class="text-3xl md:text-4xl font-extrabold {"text-white" if dark else "text-gray-900"}">{title}</{h}>{sub_html}</div>{arrows(label, dark)}</div>')


# ------------------------------------------------------------------ 1. top recruiters
def recruiters_html(logos):
    tiles = "".join(f"""
                <div class="snap-start flex-shrink-0 w-36 md:w-44 h-20 md:h-24 rounded-2xl border border-gray-100 bg-white shadow-sm hover:shadow-lg hover:-translate-y-0.5 transition flex items-center justify-center p-3">
                    <img src="{src}" alt="{alt}" loading="lazy" decoding="async" class="max-h-12 md:max-h-14 max-w-full object-contain">
                </div>""" for src, alt in logos)
    return f"""
<section id="recruiters" class="bg-white py-10 md:py-12 border-b border-gray-100" data-scroll-group>
    <div class="container mx-auto px-4">
        {head_row("Placements", "Our top recruiters", "Our trainees are placed in leading companies across India.", "companies")}
        {track(tiles, "from-white")}
        <div class="mt-3 text-center md:text-right"><a href="placement-record.html" class="inline-flex items-center gap-1 py-2 font-bold text-blue-800 hover:text-red-600">See the placement record {ic("arrow", "w-4 h-4")}</a></div>
    </div>
</section>"""


# ------------------------------------------------------------------ 2. welcome + at a glance
ABOUT = ('SUBH SNEH I.T.I. (Subh Sneh Private ITI) is a recognised private ITI in Govind Nagar, Kanpur, near Nandlal Chauraha '
         '(about 1 km from Govindpuri railway station and 1.5 km from Baradevi metro station), running since 2012. We offer the '
         'NCVT-approved Fitter and Electrician trades and Sewing Technology (COPA through a partner ITI), open to girls and boys, '
         'with a training and placement cell, apprenticeship support and scholarship help, bridging the gap between education and '
         'real industry requirements. <a href="best-private-iti-kanpur.html" class="text-blue-700 font-semibold underline">How to '
         'choose the best private ITI in Kanpur</a>.')
WHY = [("badge", "NCVT approved", "Fitter &amp; Electrician"), ("briefcase", "Placement cell", "Job fairs on campus"),
       ("train", "Easy to reach", "1 km from Govindpuri"), ("users", "Girls &amp; boys", "All trades open to girls"),
       ("cash", "Scholarship help", "UP Government scheme"), ("book", "Free library &amp; Wi-Fi", "For every trainee")]


def stat_card(num, suffix, label, sub, icon, color, count=True):
    n = f'<span data-count="{num}">{num}</span>' if count else num
    return (f'<div class="reveal group relative overflow-hidden rounded-2xl bg-white p-5 shadow-lg border-t-4 {color} hover:-translate-y-1 hover:shadow-xl transition duration-300">'
            f'<span class="absolute right-4 top-4 w-10 h-10 rounded-xl bg-blue-50 text-blue-800 flex items-center justify-center group-hover:bg-red-600 group-hover:text-white transition">{ic(icon, "w-5 h-5")}</span>'
            f'<p class="text-4xl md:text-5xl font-extrabold text-blue-950 leading-none">{n}{suffix}</p>'
            f'<p class="mt-2 font-bold text-gray-900">{label}</p><p class="text-sm text-gray-600">{sub}</p></div>')


def glance_html():
    chips = "".join(f"""
                <li class="flex items-center gap-2 sm:gap-3 rounded-xl bg-white/90 border border-gray-100 shadow-sm px-2.5 sm:px-3 py-2.5">
                    <span class="w-8 h-8 sm:w-9 sm:h-9 flex-shrink-0 rounded-lg bg-gradient-to-br from-blue-600 to-blue-900 text-white flex items-center justify-center">{ic(icon, "w-5 h-5")}</span>
                    <span class="min-w-0"><span class="block font-bold text-gray-900 leading-tight text-sm sm:text-base">{t}</span><span class="hidden sm:block text-xs text-gray-600">{s}</span></span>
                </li>""" for icon, t, s in WHY)
    return f"""
<section id="about" class="relative overflow-hidden py-14 md:py-20 bg-gradient-to-b from-blue-50 to-white">
    <div class="absolute -top-24 -left-24 w-80 h-80 bg-blue-200/40 rounded-full blur-3xl" aria-hidden="true"></div>
    <div class="absolute -bottom-24 -right-24 w-80 h-80 bg-red-200/30 rounded-full blur-3xl" aria-hidden="true"></div>
    <div class="relative container mx-auto px-4 grid lg:grid-cols-12 gap-10 lg:gap-12 items-center">
        <div class="lg:col-span-6 reveal">
            {eyebrow("Welcome to Subh Sneh ITI")}
            <h2 class="text-3xl md:text-4xl font-extrabold text-gray-900 leading-tight">Shaping the future of <span class="text-gradient-dark">industrial training</span></h2>
            <figure class="relative mt-6 mb-6">
                <div class="absolute -inset-2 md:-inset-3 bg-gradient-to-br from-blue-200 to-red-200 rounded-3xl -rotate-1" aria-hidden="true"></div>
                <img src="image/home/building-1000.webp" alt="Subh Sneh Private ITI building at 126/28 S Block, Govind Nagar, Kanpur" width="1000" height="646" loading="lazy" decoding="async" class="relative w-full aspect-[16/9] object-cover rounded-2xl shadow-xl ring-4 ring-white">
                <figcaption class="absolute bottom-3 left-3 flex items-center gap-1.5 bg-white/95 rounded-xl px-3 py-2 text-sm font-bold text-blue-900 shadow-lg">{ic("pin", "w-4 h-4 text-red-600")}Govind Nagar, Kanpur</figcaption>
                <span class="absolute -top-3 -right-1 md:-right-3 bg-red-600 text-white rounded-xl px-3 py-2 shadow-lg text-center leading-tight"><span class="block font-extrabold">NCVT</span><span class="block text-xs">Approved trades</span></span>
            </figure>
            <p class="mt-4 text-gray-700 leading-relaxed">{ABOUT}</p>
            <ul class="grid grid-cols-2 gap-2 sm:gap-2.5 mt-6">{chips}
            </ul>
            <div class="flex flex-wrap gap-3 mt-7">
                <a href="WhySubhSnehITIBest.html" class="btn-shine inline-flex items-center gap-2 bg-blue-800 hover:bg-blue-900 text-white font-bold px-5 py-3 rounded-xl shadow-lg">Why Subh Sneh ITI {ic("arrow", "w-4 h-4")}</a>
                <a href="contact.html" class="inline-flex items-center gap-2 bg-white text-blue-900 border-2 border-blue-200 hover:border-blue-400 font-bold px-5 py-2.5 rounded-xl">{ic("pin", "w-5 h-5")}Visit the campus</a>
            </div>
        </div>
        <div class="lg:col-span-6" id="stats-glance">
            <p class="reveal text-center lg:text-left text-sm font-bold uppercase tracking-[0.2em] text-gray-500 mb-4">Subh Sneh ITI at a glance</p>
            <picture class="reveal block mb-4">
                <source srcset="image/11.avif" type="image/avif">
                <img src="image/home/glance-11.webp" alt="Subh Sneh ITI trainee giving an interview to the media on campus" width="1114" height="661" loading="lazy" decoding="async" class="w-full aspect-[16/9] object-cover rounded-3xl shadow-xl ring-4 ring-white">
            </picture>
            <div class="grid grid-cols-2 gap-4">
                <div class="reveal col-span-2 relative overflow-hidden rounded-3xl bg-gradient-to-br from-blue-950 via-blue-900 to-blue-700 text-white p-6 md:p-8 shadow-2xl">
                    <div class="absolute inset-0 hero-pattern" aria-hidden="true"></div>
                    <div class="absolute -right-10 -top-10 w-44 h-44 rounded-full bg-red-500/30 blur-2xl" aria-hidden="true"></div>
                    <div class="relative flex items-center gap-5">
                        <span class="hidden sm:flex w-16 h-16 flex-shrink-0 rounded-2xl bg-gradient-to-br from-yellow-300 to-red-500 text-blue-950 items-center justify-center shadow-xl">{ic("trend", "w-8 h-8")}</span>
                        <div>
                            <p class="text-5xl md:text-6xl font-extrabold text-yellow-300 leading-none"><span data-count="1350">1350</span>+</p>
                            <p class="mt-2 text-lg font-bold">Students placed</p>
                            <p class="text-blue-100 text-sm">With companies such as Tata Motors, Maruti Suzuki, Honda and L&amp;T. <a href="placement-record.html" class="font-bold text-white underline">Placement record</a></p>
                        </div>
                    </div>
                </div>
                {stat_card("1500", "+", "Happy students", "Trained since 2012", "users", "border-red-500")}
                {stat_card("15", "+", "Instructors", "Practical &amp; theory", "user", "border-blue-600")}
                {stat_card("4", "", "Trades", "Fitter, Electrician, Sewing, COPA", "wrench", "border-amber-400")}
                {stat_card("2012", "", "Founded", "Govind Nagar, Kanpur", "star", "border-green-500", count=False)}
            </div>
        </div>
    </div>
</section>"""


# ------------------------------------------------------------------ 3. notice board
def load_notices():
    path = os.path.join(ROOT, "data", "notices.csv")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = [{k.strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f)]
    rows = [r for r in rows if r.get("title")]
    rows.sort(key=lambda r: r.get("date", ""), reverse=True)
    return rows[:6]


def notice_item(r):
    """Same markup as R.notices in all/data-sections.js."""
    try:
        d = datetime.date.fromisoformat(r.get("date", ""))
        day, mon = f"{d.day:02d}", f"{MONTHS[d.month - 1]} {d.year}"
    except ValueError:
        day, mon = "", esc(r.get("date", ""))
    tag = r.get("tag", "")
    tag_html = f'<span class="text-xs font-bold uppercase tracking-wider px-2 py-0.5 rounded-full {TAG_STYLE.get(tag.lower(), "bg-gray-100 text-gray-700")}">{esc(tag)}</span>' if tag else ""
    link = r.get("link", "")
    more = f'<a href="{esc(link)}" class="inline-flex items-center gap-1 mt-2 py-1 text-sm font-bold text-blue-800 hover:text-red-600">Read more<span class="sr-only">: {esc(r["title"])}</span> {ic("arrow", "w-4 h-4")}</a>' if link else ""
    details = f'<p class="text-gray-600 mt-1">{esc(r.get("details", ""))}</p>' if r.get("details") else ""
    return f"""
                <li class="reveal flex gap-4 p-4 md:p-5 rounded-2xl bg-white border border-gray-100 shadow-sm hover:shadow-lg hover:border-blue-200 transition">
                    <span class="flex-shrink-0 w-16 md:w-20 rounded-xl bg-gradient-to-br from-blue-700 to-blue-950 text-white text-center py-2 leading-tight self-start"><span class="block text-2xl font-extrabold">{day}</span><span class="block text-xs uppercase tracking-wide">{mon}</span></span>
                    <div class="min-w-0"><div class="flex flex-wrap items-center gap-2 mb-1">{tag_html}</div><h3 class="font-extrabold text-gray-900 text-lg leading-snug">{esc(r["title"])}</h3>{details}{more}</div>
                </li>"""


def notices_html():
    items = "".join(notice_item(r) for r in load_notices())
    return f"""
<section id="notices" class="py-14 md:py-20 bg-white" data-csv="data/notices.csv" data-render="notices" data-allow-empty>
    <div class="container mx-auto px-4">
        <div class="flex items-end justify-between gap-4 mb-6 md:mb-8 reveal">
            <div>{eyebrow("Latest updates")}<h2 class="text-3xl md:text-4xl font-extrabold text-gray-900">Notice board</h2></div>
            <a href="events.html" class="inline-flex items-center gap-1 py-2 font-bold text-blue-800 hover:text-red-600">All events {ic("arrow", "w-4 h-4")}</a>
        </div>
        <ul data-target class="grid md:grid-cols-2 gap-4">{items}
        </ul>
        <p data-empty class="text-gray-600"{" hidden" if items else ""}>No new notices right now. Call 8840315353 for the latest information.</p>
    </div>
</section>"""


# ------------------------------------------------------------------ admission 2027-28 banner
def load_seats():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "seats.csv")
    out = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                if (r.get("trade") or "").strip():
                    out[r["trade"].strip()] = ((r.get("seats") or "").strip(), (r.get("session") or "").strip())
    return out


def admission_banner_html():
    seats = load_seats()
    session = next((v[1] for v in seats.values() if v[1]), "2026-27")
    rows = "".join(f'<li class="flex justify-between gap-3 bg-white/10 rounded-xl px-4 py-2.5"><a href="{href}" class="font-semibold hover:text-yellow-200">{trade}</a>'
                   f'<span class="font-extrabold">{(n + " seats") if n.isdigit() else (n or "Call us")}</span></li>'
                   for trade, href in (("Fitter", "fitter.html"), ("Electrician", "electrician.html"), ("Sewing Technology", "sewing.html"), ("COPA", "copa.html"))
                   for n in [seats.get(trade, ("", ""))[0]])
    return f"""
<section id="admission-2027" class="py-12 md:py-16 bg-white">
    <div class="container mx-auto px-4">
        <div class="reveal relative overflow-hidden max-w-5xl mx-auto rounded-3xl bg-gradient-to-br from-blue-950 via-blue-900 to-blue-700 text-white p-6 md:p-10 shadow-2xl">
            <div class="absolute inset-0 hero-pattern" aria-hidden="true"></div>
            <div class="absolute -top-16 -right-16 w-56 h-56 bg-red-500/30 rounded-full blur-2xl" aria-hidden="true"></div>
            <div class="relative grid md:grid-cols-2 gap-8 md:gap-10 items-center">
                <div>
                    <p class="inline-flex items-center gap-2 bg-white/15 border border-white/20 rounded-full px-3 py-1 text-sm font-semibold mb-4"><span class="w-2 h-2 rounded-full bg-green-400 animate-pulse"></span>Admission 2027-28</p>
                    <h2 class="text-3xl md:text-4xl font-extrabold leading-tight">June 2027 &ndash; <span class="text-gradient">28 Aug 2027</span></h2>
                    <p class="text-blue-100 mt-3">Admission for Fitter, Electrician and Sewing Technology, open to girls and boys. Office hours: Monday to Saturday, 10 AM to 5:30 PM.</p>
                    <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 mt-6">
                        <a href="{FORM}" class="btn-shine inline-flex items-center justify-center gap-2 bg-red-600 hover:bg-red-500 text-white font-bold px-5 py-3 rounded-xl shadow-lg">{ic("form", "w-5 h-5")}Apply online</a>
                        <a href="{wa_url()}" target="_blank" rel="noopener" class="inline-flex items-center justify-center gap-2 bg-green-700 hover:bg-green-600 text-white font-bold px-5 py-3 rounded-xl shadow-lg">{wa_icon()}WhatsApp</a>
                    </div>
                </div>
                <div>
                    <p class="text-blue-100">Seats for the {session} session:</p>
                    <ul class="mt-3 space-y-2">{rows}</ul>
                </div>
            </div>
        </div>
    </div>
</section>"""


# ------------------------------------------------------------------ 4. core trades (horizontal)
TRADES = [
    ("fitter.html", "fitter-hindi.html", "image/home/trade-fitter.webp", "Fitter trainees working on an engine in the Subh Sneh ITI workshop", "ITI Fitter", "Most popular", "wrench",
     "Pipe, machine and structural fitting, with hands-on workshop practice every semester.", "2 years", "Class 10", "60"),
    ("electrician.html", "electrician-hindi.html", "image/home/trade-electrician.webp", "Electrician trainee with an electrical test board at Subh Sneh ITI", "ITI Electrician", "High demand", "bolt",
     "Safety, wiring, electrical machines, and transmission and distribution.", "2 years", "Class 10", "40"),
    ("sewing.html", "sewing-hindi.html", "image/home/trade-sewing.webp", "Sewing Technology trainees at sewing machines at Subh Sneh ITI", "Sewing Technology", "After class 8", "scissors",
     "Measuring, cutting, sewing and garment making on sewing machines.", "1 year", "Class 8", "40"),
    ("copa.html", "", "", "", "COPA (Computer)", "Coming soon", "desktop",
     "Computer Operator and Programming Assistant: now through our partner ITI, own seats coming soon.", "1 year", "Class 10", "Soon"),
]


def trades_html():
    cards = []
    for href, hi, img, alt, title, badge, icon, text, dur, elig, seats in TRADES:
        pic = (f'<img src="{img}" alt="{alt}" loading="lazy" decoding="async" class="w-full h-full object-cover group-hover:scale-110 transition duration-700">' if img else
               f'<span class="absolute inset-0 bg-gradient-to-br from-blue-900 via-blue-800 to-sky-600 flex items-center justify-center"><span class="absolute inset-0 hero-pattern"></span>'
               f'<span class="relative w-20 h-20 rounded-3xl bg-white/15 border border-white/25 text-white flex items-center justify-center animate-float">{ic(icon, "w-10 h-10")}</span></span>')
        hi_link = f'<a href="{hi}" lang="hi" class="py-2 px-1 text-sm font-bold text-gray-500 hover:text-red-600">हिंदी</a>' if hi else ""
        facts = "".join(f'<div class="rounded-xl bg-gray-50 px-2 py-2 text-center"><dt class="text-xs uppercase tracking-wide text-gray-500">{k}</dt><dd class="font-extrabold text-blue-950">{v}</dd></div>'
                        for k, v in (("Duration", dur), ("Eligibility", elig), ("Seats", seats)))
        cards.append(f"""
                <article class="snap-start flex-shrink-0 w-[82vw] sm:w-80 lg:w-[22rem] group flex flex-col bg-white rounded-3xl shadow-md hover:shadow-2xl hover:-translate-y-1 transition duration-300 overflow-hidden">
                    <a href="{href}" class="relative block aspect-[16/10] overflow-hidden bg-blue-900" tabindex="-1" aria-hidden="true">{pic}
                        <span class="absolute inset-0 bg-gradient-to-t from-blue-950/70 via-transparent to-transparent"></span>
                        <span class="absolute top-3 left-3 bg-red-600 text-white text-xs font-extrabold uppercase tracking-wider rounded-full px-3 py-1 shadow-lg">{badge}</span>
                        <span class="absolute bottom-3 left-3 w-11 h-11 rounded-xl bg-white text-blue-900 flex items-center justify-center shadow-lg">{ic(icon)}</span>
                    </a>
                    <div class="p-5 flex flex-col flex-1">
                        <h3 class="text-xl font-extrabold text-gray-900"><a href="{href}" class="inline-block py-1 hover:text-blue-800">{title}</a></h3>
                        <p class="text-gray-600 mt-1 text-sm leading-relaxed">{text}</p>
                        <dl class="grid grid-cols-3 gap-2 mt-4">{facts}</dl>
                        <div class="flex items-center justify-between mt-auto pt-4">
                            <a href="{href}" class="inline-flex items-center gap-1 py-2 font-bold text-blue-800 hover:text-red-600">Course details<span class="sr-only">: {title}</span> {ic("arrow", "w-4 h-4")}</a>{hi_link}
                        </div>
                    </div>
                </article>""")
    cards.append(f"""
                <div class="snap-start flex-shrink-0 w-[82vw] sm:w-80 lg:w-[22rem] relative overflow-hidden rounded-3xl bg-gradient-to-br from-red-600 to-red-700 text-white p-7 flex flex-col justify-center shadow-md">
                    <div class="absolute -right-12 -top-12 w-48 h-48 rounded-full bg-white/10" aria-hidden="true"></div>
                    <span class="relative w-14 h-14 rounded-2xl bg-white/15 flex items-center justify-center mb-4">{ic("chat", "w-7 h-7")}</span>
                    <h3 class="relative text-2xl font-extrabold">Not sure which trade?</h3>
                    <p class="relative text-white mt-2">Talk to our counsellors. We will help you choose the right trade for your marks and interests.</p>
                    <div class="relative flex flex-col gap-2 mt-6">
                        <a href="tel:+918840315353" class="inline-flex items-center justify-center gap-2 bg-white text-red-700 font-extrabold px-5 py-3 rounded-xl">{ic("phone", "w-5 h-5")}Call 8840315353</a>
                        <a href="{wa_url()}" target="_blank" rel="noopener" class="inline-flex items-center justify-center gap-2 bg-green-700 hover:bg-green-600 text-white font-bold px-5 py-3 rounded-xl">{wa_icon()}WhatsApp</a>
                    </div>
                </div>""")
    return f"""
<section id="trades" class="py-14 md:py-20 bg-gray-50" data-scroll-group>
    <div class="container mx-auto px-4">
        {head_row("Courses", "Our core trades", "NCVT-approved trades with hands-on workshop training. Admission 2027-28: June to 28 August 2027.", "trade")}
        {track("".join(cards), "from-gray-50")}
    </div>
</section>"""


# ------------------------------------------------------------------ 5. facilities (horizontal, real photos only)
FACILITIES = [
    ("image/tour/01-building.webp", "Our campus", "The Subh Sneh ITI building at 126/28 S Block, Govind Nagar, near Nandlal Chauraha.", "contact.html", "How to reach us"),
    ("image/tour/02-fitter-workshop.webp", "Fitter workshop", "Trainees practise bench work, filing and fitting on their own vices.", "fitter.html", "ITI Fitter"),
    ("image/home/fac-machine-shop.webp", "Machine shop", "Lathe and drilling machines for hands-on machining practice.", "fitter.html", "What Fitters learn"),
    ("image/tour/03-engine-training.webp", "Engine training", "Learning on a real engine with the instructor.", "fitter.html", "Workshop training"),
    ("image/home/fac-electrical-lab.webp", "Electrical lab", "Wiring boards, motors and electrical panels for Electrician trainees.", "electrician.html", "ITI Electrician"),
    ("image/tour/05-sewing-lab.webp", "Sewing lab", "A room full of sewing machines for the Sewing Technology trade.", "sewing.html", "Sewing Technology"),
    ("image/home/fac-computer-lab.webp", "Computer lab &amp; Wi-Fi", "Computers with MS Office and free Wi-Fi for trainees.", "itlab.html", "About the computer lab"),
    ("image/home/fac-smart-class.webp", "Seminars &amp; smart class", "Guest lectures and career talks with a projector and screen.", "events.html", "Events on campus"),
    ("image/tour/07-yoga.webp", "Yoga &amp; wellness", "Free yoga classes for trainees on campus.", "yoga.html", "About yoga classes"),
    ("image/home/fac-health-camp.webp", "Health check-ups", "Free health check-up camps and first aid on campus.", "emg.html", "Medical arrangements"),
]


def facilities_html():
    cards = "".join(f"""
                <a href="{href}" class="snap-start flex-shrink-0 w-[78vw] sm:w-72 md:w-80 group rounded-2xl overflow-hidden bg-white/5 border border-white/10 hover:bg-white/10 hover:-translate-y-1 transition duration-300">
                    <span class="relative block aspect-[4/3] overflow-hidden bg-blue-900">
                        <img src="{img}" alt="{title} at Subh Sneh ITI, Kanpur" loading="lazy" decoding="async" class="w-full h-full object-cover group-hover:scale-110 transition duration-700">
                        <span class="absolute inset-0 bg-gradient-to-t from-blue-950/60 via-transparent to-transparent"></span>
                    </span>
                    <span class="block p-5">
                        <span class="block text-xl font-extrabold">{title}</span>
                        <span class="block text-blue-100 mt-1 text-sm leading-relaxed">{text}</span>
                        <span class="inline-flex items-center gap-1 mt-3 text-sm font-bold text-yellow-300 group-hover:gap-2 transition-all">{label} {ic("arrow", "w-4 h-4")}</span>
                    </span>
                </a>""" for img, title, text, href, label in FACILITIES)
    more = "".join(f'<span class="inline-flex items-center gap-1.5 bg-white/10 border border-white/15 rounded-full px-3 py-1.5 text-sm font-semibold">{ic("check", "w-4 h-4 text-green-300")}{t}</span>'
                   for t in ("Free library", "Free Wi-Fi", "Power backup", "Student council &amp; clubs", "First aid"))
    return f"""
<section id="facilities" class="relative overflow-hidden py-14 md:py-20 bg-gradient-to-br from-blue-950 via-blue-900 to-blue-800 text-white" data-scroll-group>
    <div class="absolute inset-0 hero-pattern" aria-hidden="true"></div>
    <div class="absolute -top-32 right-0 w-96 h-96 bg-red-500/20 rounded-full blur-3xl" aria-hidden="true"></div>
    <div class="relative container mx-auto px-4">
        {head_row("Campus &amp; facilities", "Facilities on our campus", "Real photos from our workshops, labs and classrooms. Come and see them: Monday to Saturday, 10 AM to 5:30 PM.", "facility", dark=True)}
        {track(cards, "from-blue-900")}
        <div class="flex flex-wrap items-center gap-2 mt-6">{more}
            <a href="Gallery/gallery1.html" class="inline-flex items-center gap-2 ml-auto py-2 font-bold text-white hover:text-yellow-300">{ic("photo", "w-5 h-5")}See all photos {ic("arrow", "w-4 h-4")}</a></div>
    </div>
</section>"""


# ------------------------------------------------------------------ 6. admission steps + callback form
STEPS = [("cap", "Choose your trade", 'Fitter, Electrician or Sewing Technology. Not sure? <a href="tel:+918840315353" class="font-bold text-blue-800 underline">Call us</a>.'),
         ("form", "Apply", 'Online on the <a href="https://www.scvtup.in/" target="_blank" rel="noopener" class="font-bold text-blue-800 underline">UP SCVT portal</a> (ITI code 2728), or visit us for a management seat.'),
         ("book", "Bring your documents", 'Aadhaar card, class 10 marksheet (class 8 for Sewing) and 4 passport-size photos. <a href="downloads.html" class="font-bold text-blue-800 underline">Checklist</a>'),
         ("star", "Start your training", "Complete verification at the institute and join your batch.")]


def admission_html(form):
    steps = "".join(f"""
                <li class="reveal reveal-d{i} relative flex sm:block gap-4 rounded-2xl bg-white border border-gray-100 shadow-sm p-4 sm:p-5 hover:shadow-lg transition">
                    <span class="absolute right-4 top-3 text-5xl font-extrabold text-blue-900/10 select-none" aria-hidden="true">{i + 1}</span>
                    <span class="w-11 h-11 flex-shrink-0 rounded-xl bg-gradient-to-br from-blue-600 to-blue-900 text-white flex items-center justify-center sm:mb-3">{ic(icon, "w-5 h-5")}</span>
                    <div class="min-w-0"><h3 class="font-extrabold text-gray-900 text-lg"><span class="sr-only">Step {i + 1}: </span>{t}</h3>
                    <p class="text-gray-600 text-sm mt-1 leading-relaxed">{d}</p></div>
                </li>""" for i, (icon, t, d) in enumerate(STEPS))
    return f"""
<section id="admissions-contact" class="py-14 md:py-20 bg-gradient-to-b from-blue-50 to-white">
    <div class="container mx-auto px-4 grid lg:grid-cols-12 gap-8 lg:gap-12 items-start">
        <div class="lg:col-span-7">
            <div class="reveal">{eyebrow("Admission 2027-28")}<h2 class="text-3xl md:text-4xl font-extrabold text-gray-900">Take admission in 4 simple steps</h2>
                <p class="text-gray-600 mt-2">Admission runs from June 2027 to 28 August 2027. The office is open Monday to Saturday, 10 AM to 5:30 PM.</p></div>
            <ol class="grid sm:grid-cols-2 gap-3 sm:gap-4 mt-6">{steps}
            </ol>
            <div class="flex flex-wrap gap-3 mt-6">
                <a href="{FORM}" class="btn-shine inline-flex items-center gap-2 bg-red-600 hover:bg-red-500 text-white font-bold px-5 py-3 rounded-xl shadow-lg">{ic("form", "w-5 h-5")}Apply online</a>
                <a href="downloads.html" class="inline-flex items-center gap-2 bg-white text-blue-900 border-2 border-blue-200 hover:border-blue-400 font-bold px-5 py-2.5 rounded-xl">{ic("download", "w-5 h-5")}Prospectus (PDF)</a>
            </div>
        </div>
        <div class="lg:col-span-5 reveal reveal-d2">
            <div class="bg-white rounded-3xl shadow-2xl p-6 md:p-8 border-t-4 border-red-600">
                <h2 class="text-2xl font-extrabold text-gray-900">Request a callback</h2>
                <p class="text-gray-600 text-sm mt-1 mb-5">Leave your number and our admission team will call you back.</p>
                {form}
                <p class="text-center text-sm text-gray-600 mt-4">Or call <a href="tel:+918840315353" class="font-bold text-blue-800">8840315353</a> &middot; <a href="{wa_url()}" target="_blank" rel="noopener" class="font-bold text-green-700">WhatsApp</a></p>
            </div>
        </div>
    </div>
</section>"""


# ------------------------------------------------------------------ 7. campus events (horizontal)
HOME_EVENTS = [  # newest first is not required; edit here (copied from the old homepage cards on 2026-11-30)
    ("image/Events/00.jpeg", "12", "Aug", "Mega Job Fair 2026", "More than 20 companies came to campus for on-the-spot interviews for all final-year trades.", "ins_placement.html"),
    ("image/Events/05.jpeg", "05", "Apr", "Rojgar Mela 2025", "More than 25 companies came to campus for on-the-spot interviews and job offers for all final-year trades.", "ins_placement.html"),
    ("image/Events/01.jpg", "22", "Sep", "Industrial Safety Workshop", "A guest lecture and hands-on workshop on modern industrial safety standards and first aid.", "emg.html"),
    ("image/Events/02.jpg", "05", "Oct", "New Batch Orientation", "Welcoming the 2026 batch: introduction to the faculty, syllabus and institute guidelines.", "events.html"),
    ("image/Events/07.jpeg", "21", "Jun", "International Yoga Day", "Yoga sessions, wellness activities and awareness about health and mindfulness on International Yoga Day 2026.", "yoga.html"),
    ("image/Events/12.jpeg", "12", "Jul", "Career Counseling Seminar", "Guidance on career planning, higher education and professional opportunities.", "events.html"),
    ("image/Events/09.jpeg", "28", "Jul", "Mobile/Tablet Distribution 2025", "Government tablets distributed under the Digi Shakti scheme to promote digital education.", "events.html"),
    ("image/Events/08.jpeg", "18", "Aug", "Tablet Distribution 2024", "Government-issued tablets distributed to students to promote digital education.", "events.html"),
    ("image/Events/10.jpeg", "14", "Jan", "Free Health Checkup Campaign", "Free medical consultations, screenings and health awareness for students.", "emg.html"),
    ("image/Events/11.jpeg", "22", "Sep", "Academic Award Distribution", "A ceremony recognising students for outstanding academic performance and achievements.", "events.html"),
]


def events_html():
    cards = "".join(f"""
                <article class="snap-start flex-shrink-0 w-[80vw] sm:w-80 group bg-white rounded-2xl shadow-md hover:shadow-2xl hover:-translate-y-1 transition duration-300 overflow-hidden flex flex-col">
                    <div class="relative aspect-[16/10] overflow-hidden bg-gray-200">
                        <img src="{img}" alt="{title} at Subh Sneh ITI" loading="lazy" decoding="async" class="w-full h-full object-cover group-hover:scale-110 transition duration-700">
                        <span class="absolute top-3 left-3 bg-red-600 text-white rounded-xl px-3 py-1.5 text-center shadow-lg leading-none"><span class="block text-xl font-extrabold">{d}</span><span class="block text-xs uppercase tracking-wider">{m}</span></span>
                    </div>
                    <div class="p-5 flex flex-col flex-1">
                        <h3 class="font-extrabold text-lg text-gray-900 group-hover:text-blue-800 transition">{title}</h3>
                        <p class="text-gray-600 text-sm mt-1 leading-relaxed">{text}</p>
                        <a href="{href}" class="inline-flex items-center gap-1 mt-auto pt-3 text-sm font-bold text-blue-800 hover:text-red-600">Read more<span class="sr-only">: {title}</span> {ic("arrow", "w-4 h-4")}</a>
                    </div>
                </article>""" for img, d, m, title, text, href in HOME_EVENTS)
    return f"""
<section id="events" class="py-14 md:py-20 bg-gray-50" data-scroll-group>
    <div class="container mx-auto px-4">
        {head_row("Campus life", "Campus events &amp; news", "Job fairs, workshops, seminars and celebrations at Subh Sneh ITI.", "event")}
        {track(cards, "from-gray-50")}
        <div class="mt-3 text-center md:text-right"><a href="events.html" class="inline-flex items-center gap-1 py-2 font-bold text-blue-800 hover:text-red-600">See all events {ic("arrow", "w-4 h-4")}</a></div>
    </div>
</section>"""


LEAD_OLD = """<h2 class="text-3xl font-bold text-gray-800 mb-2 font-heading">Messages from Leadership</h2>
                <div class="w-16 h-1 bg-red-600 mx-auto"></div>"""
LEAD_NEW = """<p class="text-red-600 uppercase tracking-[0.2em] text-xs md:text-sm font-bold mb-2">Leadership</p>
                <h2 class="text-3xl md:text-4xl font-extrabold text-gray-900">Messages from our leadership</h2>"""


# ------------------------------------------------------------------ success stories (from data/success-stories.csv)
def load_stories():
    path = os.path.join(ROOT, "data", "success-stories.csv")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [{k.strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f) if (r.get("name") or "").strip()]


def story_card(r):
    """Same markup as R.stories in all/data-sections.js."""
    name = esc(r["name"])
    photo = r.get("photo", "")
    pic = (f'<img src="image/students/{esc(photo)}" alt="{name}" loading="lazy" class="w-full h-full object-cover">'
           if re.fullmatch(r"[\w\-. ()]+\.(jpe?g|png|webp|avif)", photo, re.I) else
           f'<span class="text-xl font-extrabold text-white">{esc("".join(p[0] for p in r["name"].split()[:2]).upper())}</span>')
    meta = " &middot; ".join(esc(x) for x in (r.get("trade", ""), r.get("year", "")) if x)
    quote = f'<blockquote class="relative text-gray-700 italic leading-relaxed">&ldquo;{esc(r["quote"])}&rdquo;</blockquote>' if r.get("quote") else ""
    company = f'<span class="block text-sm text-gray-600">Placed at <strong class="text-blue-900">{esc(r["company"])}</strong></span>' if r.get("company") else ""
    return (f'<figure data-story class="snap-start flex-shrink-0 w-[82vw] sm:w-80 relative bg-white rounded-3xl shadow-md border-t-4 border-blue-800 p-6 flex flex-col">'
            f'<span class="absolute right-5 top-1 text-7xl leading-none font-extrabold text-blue-900/10 select-none" aria-hidden="true">&ldquo;</span>{quote}'
            f'<figcaption class="flex items-center gap-3 mt-auto pt-5"><span class="w-14 h-14 flex-shrink-0 rounded-full overflow-hidden ring-4 ring-blue-100 bg-gradient-to-br from-blue-600 to-blue-900 flex items-center justify-center">{pic}</span>'
            f'<span class="min-w-0"><span class="block font-extrabold text-gray-900">{name}</span>'
            f'{f"<span class=\"block text-sm font-semibold text-red-600\">{meta}</span>" if meta else ""}{company}</span></figcaption></figure>')


def stories_html():
    rows = load_stories()
    return f"""
<section id="success-stories" class="py-14 md:py-20 bg-white" data-scroll-group data-csv="data/success-stories.csv" data-render="stories"{"" if rows else " hidden"}>
    <div class="container mx-auto px-4">
        {head_row("Success stories", "Student success stories", "Our trainees who are now building their careers in industry.", "story")}
        {track("".join(story_card(r) for r in rows), "from-white").replace('data-track tabindex="0"', 'data-track data-target id="success-track" tabindex="0"')}
        <div class="mt-3 text-center md:text-right"><a href="placement-record.html" class="inline-flex items-center gap-1 py-2 font-bold text-blue-800 hover:text-red-600">See the placement record {ic("arrow", "w-4 h-4")}</a></div>
    </div>
</section>"""


# ------------------------------------------------------------------ 8. quick links
QUICK = [("downloads.html", "download", "Prospectus 2027-28", "Download the PDF"), ("career-guide.html", "trend", "Career guide", "Jobs after ITI"),
         ("results.html", "star", "Exams &amp; results", "Check your result"), ("placement-record.html", "users", "Placement record", "Year by year"),
         ("hindi.html", "chat", "हिंदी में जानकारी", "Information in Hindi")]


def quick_html():
    tiles = "".join(f"""
            <a href="{h}" class="reveal reveal-d{i % 4} group flex items-center gap-2.5 sm:gap-3 rounded-2xl bg-white border border-gray-100 shadow-sm p-3 sm:p-4 hover:shadow-xl hover:-translate-y-1 hover:border-blue-200 transition duration-300"{' lang="hi"' if h == "hindi.html" else ""}>
                <span class="w-11 h-11 flex-shrink-0 rounded-xl bg-blue-50 text-blue-800 flex items-center justify-center group-hover:bg-red-600 group-hover:text-white transition">{ic(icon, "w-5 h-5")}</span>
                <span class="min-w-0"><span class="block font-extrabold text-gray-900 leading-tight text-sm sm:text-base">{t}</span><span class="hidden sm:block text-xs text-gray-600" lang="en">{s}</span></span>
            </a>""" for i, (h, icon, t, s) in enumerate(QUICK))
    return f"""
<section id="quick-links" class="py-10 md:py-12 bg-gray-50 border-y border-gray-100">
    <div class="container mx-auto px-4">
        <h2 class="reveal text-2xl font-extrabold text-gray-900 mb-5">Helpful links</h2>
        <div class="grid grid-cols-2 lg:grid-cols-5 gap-3">{tiles}
        </div>
    </div>
</section>"""


# ------------------------------------------------------------------ 9. FAQ
HOME_FAQ = [
    ("Which trades does Subh Sneh ITI offer?", 'Fitter (2 years, 60 seats), Electrician (2 years, 40 seats) and Sewing Technology (1 year, 40 seats). COPA (computer trade, 1 year) is offered through our partner ITI, and our own COPA seats are coming soon. See the <a href="fitter.html" class="text-blue-700 font-bold underline">Fitter</a>, <a href="electrician.html" class="text-blue-700 font-bold underline">Electrician</a> and <a href="sewing.html" class="text-blue-700 font-bold underline">Sewing Technology</a> pages.'),
    ("Is Subh Sneh ITI NCVT approved?", "Yes. The Fitter and Electrician trades are NCVT-approved, and the institute&rsquo;s NCVT MIS ITI code is PU09002115. Its UP SCVT ITI code is 2728, which you choose during online admission."),
    ("When does admission for 2027-28 start?", "Admission for the 2027-28 session runs from June 2027 to 28 August 2027. The office is open Monday to Saturday, 10:00 AM to 5:30 PM."),
    ("What is the eligibility for ITI admission?", "Fitter and Electrician: class 10 pass with Science. Sewing Technology: class 8 pass. COPA: class 10 pass."),
    ("What is the fee, and is there a scholarship?", "The tuition fee is set each year by NCVT/DGT and the government; call 8840315353 for this session&rsquo;s fee. The UP Government scholarship reimburses approximately the whole tuition fee for eligible students, as per government rules."),
    ("Can girls take admission?", "Yes. All trades at Subh Sneh ITI, including Fitter and Electrician, are open to girls and boys."),
    ("Does Subh Sneh ITI help with placement?", 'Yes. Our placement cell organises campus interviews and job fairs (25+ companies at Rojgar Mela 2025 and 20+ at the Mega Job Fair 2026) and helps trainees with apprenticeships. See <a href="ins_placement.html" class="text-blue-700 font-bold underline">campus placement</a>.'),
    ("Is a private ITI certificate valid for government jobs?", "Yes. The certificate is issued by the council (NCVT or SCVT), not by the institute, so it is the same as a government ITI certificate for the same trade."),
    ("Which documents do I need for admission?", 'Aadhaar card, class 10 marksheet (class 8 for Sewing Technology) and 4 passport-size photos. See the full <a href="downloads.html" class="text-blue-700 font-bold underline">documents checklist</a>.'),
    ("Where is Subh Sneh ITI?", "126/28 S Block, Govind Nagar, Kanpur 208006, near Nandlal Chauraha: about 1 km from Govindpuri railway station and 1.5 km from Baradevi metro station."),
]


def faq_html():
    ld = json.dumps(faq_schema(HOME_FAQ), ensure_ascii=False, indent=1)
    return f"""
<section id="faq" class="py-14 md:py-20 bg-white">
    <div class="container mx-auto px-4 max-w-6xl">
        <div class="text-center mb-10 reveal">{eyebrow("Questions")}<h2 class="text-3xl md:text-4xl font-extrabold text-gray-900">Frequently asked questions</h2>
            <p class="mt-3 text-lg text-gray-600">Still have a question? Call <a href="tel:+918840315353" class="font-bold text-blue-800 hover:text-red-600">8840315353</a> or <a href="{wa_url()}" target="_blank" rel="noopener" class="font-bold text-green-700 hover:text-green-600">chat on WhatsApp</a>.</p></div>
        {faq(HOME_FAQ).replace('<div class="space-y-4">', '<div class="grid lg:grid-cols-2 gap-4 items-start">', 1).replace(' open>', '>', 1)}
    </div>
</section>
<script type="application/ld+json">
{ld}
</script>"""


# ------------------------------------------------------------------ page scripts
SCRIPTS = """
<script>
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
(function () {
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    // fade-in on scroll
    var items = document.querySelectorAll('.reveal');
    if (!('IntersectionObserver' in window)) { items.forEach(function (el) { el.classList.add('is-visible'); }); }
    else {
        var io = new IntersectionObserver(function (entries) {
            entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-visible'); io.unobserve(e.target); } });
        }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
        items.forEach(function (el) { io.observe(el); });
    }
    // horizontal scrollers: arrows switch off at the ends, edge fades show when there is more to see
    document.querySelectorAll('[data-scroll-group]').forEach(function (g) {
        var t = g.querySelector('[data-track]'), prev = g.querySelector('[data-prev]'), next = g.querySelector('[data-next]'),
            fl = g.querySelector('[data-fade-l]'), fr = g.querySelector('[data-fade-r]'), box = g.querySelector('[data-arrows]');
        if (!t || !prev || !next) return;
        function update() {
            var max = t.scrollWidth - t.clientWidth - 2, x = t.scrollLeft;
            prev.disabled = x <= 2; next.disabled = x >= max;
            if (box) box.style.visibility = max > 0 ? '' : 'hidden';
            if (fl) fl.style.opacity = x > 2 ? '1' : '0';
            if (fr) fr.style.opacity = x < max ? '1' : '0';
        }
        function step() { var c = t.firstElementChild; return c ? c.getBoundingClientRect().width + 20 : 300; }
        prev.addEventListener('click', function () { t.scrollBy({ left: -step(), behavior: reduce ? 'auto' : 'smooth' }); });
        next.addEventListener('click', function () { t.scrollBy({ left: step(), behavior: reduce ? 'auto' : 'smooth' }); });
        t.addEventListener('scroll', update, { passive: true });
        if ('MutationObserver' in window) new MutationObserver(update).observe(t, { childList: true });
        window.addEventListener('resize', update);
        window.addEventListener('load', update);
        update();
    });
    // count-up numbers
    var nums = document.querySelectorAll('[data-count]');
    if (reduce || !('IntersectionObserver' in window)) return;
    var co = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
            if (!e.isIntersecting) return;
            co.unobserve(e.target);
            var el = e.target, end = +el.getAttribute('data-count'), t0 = null;
            function tick(ts) { if (!t0) t0 = ts; var p = Math.min((ts - t0) / 1400, 1); el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(tick); }
            requestAnimationFrame(tick);
        });
    }, { threshold: 0.6 });
    nums.forEach(function (n) { co.observe(n); });
})();
</script>"""


# ------------------------------------------------------------------ homepage <head>: description, robots/sharing tags, structured data
HOME_DESC = ("Private ITI in Govind Nagar, Kanpur since 2012: NCVT Fitter and Electrician, Sewing Technology, placement support "
             "and UP scholarship. Call 8840315353.")


def head_seo(doc):
    end = doc.index("</head>")
    head, rest = doc[:end], doc[end:]
    ld = ("<!-- ss:ld -->\n<script type=\"application/ld+json\">\n" + json.dumps(ORG_SCHEMA, ensure_ascii=False, indent=2) + "\n</script>\n"
          "<script type=\"application/ld+json\">\n" + json.dumps(WEBSITE_SCHEMA, ensure_ascii=False, indent=2) + "\n</script>\n<!-- /ss:ld -->")
    if "<!-- ss:ld -->" in head:
        head = head[:head.index("<!-- ss:ld -->")] + ld + head[head.index("<!-- /ss:ld -->") + len("<!-- /ss:ld -->"):]
    else:
        m = re.search(r'(?s)<script type="application/ld\+json">.*?</script>', head)
        head = head[:m.start()] + ld + head[m.end():]
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{HOME_DESC}">', head, count=1)
    head = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{HOME_DESC}">', head, count=1)
    if 'name="robots"' not in head:
        head = head.replace('<link rel="alternate" hreflang="x-default" href="https://subhsnehiti.com/">',
                            '<link rel="alternate" hreflang="x-default" href="https://subhsnehiti.com/">\n<meta name="robots" content="index, follow, max-image-preview:large">', 1)
    if 'og:locale' not in head:
        head = head.replace('<meta property="og:url" content="https://subhsnehiti.com/">',
                            '<meta property="og:url" content="https://subhsnehiti.com/">\n<meta property="og:locale" content="en_IN">', 1)
    if 'twitter:card' not in head:
        head = head.replace('<meta property="og:image" content="https://subhsnehiti.com/image/og-image.jpg">',
                            '<meta property="og:image" content="https://subhsnehiti.com/image/og-image.jpg">\n<meta name="twitter:card" content="summary_large_image">', 1)
    return head + rest


# ------------------------------------------------------------------ assemble
# ------------------------------------------------------------------ 13. visit us: route map + Google map (same as the contact page)
def location_html():
    return f"""
<section id="location" class="py-14 md:py-20 bg-gray-50 border-t border-gray-100">
    <div class="container mx-auto px-4">
        <div class="text-center max-w-2xl mx-auto mb-8 md:mb-10 reveal">{eyebrow("Visit us")}<h2 class="text-3xl md:text-4xl font-extrabold text-gray-900">How to reach Subh Sneh ITI</h2>
            <p class="text-gray-600 mt-3 text-lg">126/28 S Block, Govind Nagar, near Nandlal Chauraha: 1.2 km from Govindpuri railway station and 1.6 km from Baradevi metro.</p></div>
        {route_map_figure()}
        <div class="mt-10 md:mt-14">{google_map_card()}</div>
    </div>
</section>"""


def section_by_id(region, sid):
    i = region.index(f'<section id="{sid}"')
    j = region.index("</section>", i) + len("</section>")
    return region[i:j]


def build(doc):
    if START not in doc:  # first run: wrap everything between the hero slider and the footer
        first = min(doc.index(m) for m in ("<!-- ss:why -->", "<!-- Top Recruiters Section -->") if m in doc)
        doc = doc[:first] + START + "\n" + doc[first:]
        f = doc.index('<footer class="bg-gray-900')
        doc = doc[:f] + END + "\n" + doc[f:]
    a, b = doc.index(START) + len(START), doc.index(END)
    region = doc[a:b]
    kept = {sid: section_by_id(region, sid) for sid in KEEP}
    form = re.search(r"(?s)<form .*?</form>", region).group(0)
    logos, seen = [], set()
    for src, alt in re.findall(r'<img[^>]*src="(image/CompanyLogo/[^"]+)"[^>]*alt="([^"]*)"', region):
        if src not in seen:
            seen.add(src); logos.append((src, alt))
    assert len(logos) >= 10, "company logos not found"
    kept["leadership"] = kept["leadership"].replace(LEAD_OLD, LEAD_NEW)
    order = [recruiters_html(logos), glance_html(), trades_html(), facilities_html(), admission_banner_html(), admission_html(form),
             stories_html(), "\n" + kept["leadership"], events_html(), notices_html(), quick_html(), faq_html(), location_html()]
    doc = doc[:a] + "\n" + "\n".join(order) + "\n" + doc[b:]
    # page scripts (once, before </body>)
    s0, s1 = "<!-- ss:scripts -->", "<!-- /ss:scripts -->"
    if s0 in doc:
        doc = doc[:doc.index(s0)] + s0 + SCRIPTS + "\n" + s1 + doc[doc.index(s1) + len(s1):]
    else:
        doc = doc.replace("</body>", s0 + SCRIPTS + "\n" + s1 + "\n</body>")
    doc = head_seo(doc)
    if "classList.add('js')" not in doc:
        doc = doc.replace("<head>", "<head>\n    <script>document.documentElement.classList.add('js');</script>", 1)
    return doc


if __name__ == "__main__":
    path = os.path.join(ROOT, "index.html")
    doc = build(open(path, encoding="utf-8").read())
    open(path, "w", encoding="utf-8").write(doc)
    print(f"homepage body written ({len(load_notices())} notices)")
