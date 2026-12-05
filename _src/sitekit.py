"""Shared building blocks for the generated pages of subhsnehiti.com (used by build_pages.py).
Header and footer are copied from index.html at build time so every page matches the homepage."""
import json, os, re

BASE = "https://subhsnehiti.com/"
FORM = "admission-enquiry.html"  # on-site enquiry form (built by build_extra.py, script all/forms.js); was a Google Form until 2026-12-02
MAPS = "https://www.google.com/maps/search/?api=1&query=Subhsneh+Pvt.+ITI%2C+Govind+Nagar%2C+Kanpur"
ADDRESS = "126/28 S Block, Govind Nagar, Kanpur - 208006 (near Nandlal Chauraha)"
RS = "&#8377;"
LABELS = {
    "en": {"apply": "Apply online", "call": "Call 8840315353", "call_short": "Call", "apply_short": "Apply", "wa": "Chat on WhatsApp", "directions": "Get directions", "eyebrow_place": "Placements"},
    "hi": {"apply": "ऑनलाइन आवेदन करें", "call": "कॉल करें 8840315353", "call_short": "कॉल", "apply_short": "आवेदन", "wa": "व्हाट्सऐप पर बात करें", "directions": "रास्ता देखें", "eyebrow_place": "प्लेसमेंट"},
}
CSS_VERSION = "20261202b"
FORMS_JS = "all/forms.js?v=20261202b"  # bump the v= number (here and in index.html) whenever all/forms.js changes
WA_NUMBER = "916388880489"  # WhatsApp (calls stay on 8840315353)
WA_DISPLAY = "6388880489"
WA_TEXT = {"en": "Hello%2C%20I%20want%20information%20about%20ITI%20admission%20at%20Subh%20Sneh%20ITI.",
           "hi": "%E0%A4%A8%E0%A4%AE%E0%A4%B8%E0%A5%8D%E0%A4%A4%E0%A5%87%2C%20%E0%A4%AE%E0%A5%81%E0%A4%9D%E0%A5%87%20%E0%A4%B6%E0%A5%81%E0%A4%AD%20%E0%A4%B8%E0%A5%8D%E0%A4%A8%E0%A5%87%E0%A4%B9%20%E0%A4%86%E0%A4%88%E0%A4%9F%E0%A5%80%E0%A4%86%E0%A4%88%20%E0%A4%AE%E0%A5%87%E0%A4%82%20%E0%A4%8F%E0%A4%A1%E0%A4%AE%E0%A4%BF%E0%A4%B6%E0%A4%A8%20%E0%A4%95%E0%A5%80%20%E0%A4%9C%E0%A4%BE%E0%A4%A8%E0%A4%95%E0%A4%BE%E0%A4%B0%E0%A5%80%20%E0%A4%9A%E0%A4%BE%E0%A4%B9%E0%A4%BF%E0%A4%8F%E0%A5%A4"}
WA_PATH = "M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"


# ------------------------------------------------------------------ language toggle (EN | हिंदी) in the header
# English page -> its Hindi version. English pages without one switch to the Hindi home page;
# Hindi pages without an English pair switch to the English home page.
# ---- location: Google Maps listing "Subh Sneh ITI" (place id below) and the route map image
PLACE_ID = "ChIJ0e5AnpBHnDkRWM5Lm9W4IFk"
DIRECTIONS = "https://www.google.com/maps/dir/?api=1&amp;destination=Subh+Sneh+ITI%2C+Govind+Nagar%2C+Kanpur&amp;destination_place_id=ChIJ0e5AnpBHnDkRWM5Lm9W4IFk"
GMAP_EMBED = "https://maps.google.com/maps?q=Subhsneh+Pvt.+ITI,+Govind+Nagar,+Kanpur&amp;t=&amp;z=16&amp;ie=UTF8&amp;iwloc=&amp;output=embed"
GREVIEWS = "https://search.google.com/local/reviews?placeid=" + PLACE_ID
MAP_ALT = ("Route map to Subh Sneh ITI, 126/28 S Block, Govind Nagar, Kanpur. From Nandlal Chauraha go 200 m south on Barra Bypass Road (towards Parag Dairy), "
           "turn left at the Indian Oil petrol pump (Shani Dev Mandir is opposite) and go 400 m; the institute is on the left. "
           "Govindpuri railway station is 1.2 km away by road and Baradevi metro station 1.6 km.")
# The footer in index.html marks its map column with <!-- ss:footer-map -->. Generated pages get this Google map there;
# pages that show route_map_figure() + google_map_card() themselves (homepage, contact) keep the quick links instead.
FOOTER_MAP = '<div class="h-64 rounded-lg overflow-hidden shadow-lg">\n                <iframe title="Map: Subh Sneh Private ITI, Govind Nagar, Kanpur" src="https://maps.google.com/maps?q=Subhsneh+Pvt.+ITI,+Govind+Nagar,+Kanpur&t=&z=15&ie=UTF8&iwloc=&output=embed" width="100%" height="100%" style="border:0;" allowfullscreen="" loading="lazy"></iframe>\n            </div>'
_FOOTER_SLOT = re.compile(r"(?s)<!-- ss:footer-map -->(.*?)<!-- /ss:footer-map -->")


def footer_variants(footer):
    """(footer with the Google map column, footer with the quick-links column)."""
    return _FOOTER_SLOT.sub(lambda m: FOOTER_MAP, footer), _FOOTER_SLOT.sub(lambda m: m.group(1), footer)


LANG_PAIRS = {"index.html": "hindi.html", "fitter.html": "fitter-hindi.html", "electrician.html": "electrician-hindi.html",
              "sewing.html": "sewing-hindi.html", "what-to-do-after-iti.html": "iti-ke-baad-kya-kare.html",
              "iti-apprenticeship-guide.html": "iti-apprenticeship-hindi.html", "iti-vs-polytechnic.html": "iti-ya-polytechnic.html",
              "government-jobs-after-iti.html": "iti-ke-baad-sarkari-naukri.html"}
HI_TO_EN = {v: k for k, v in LANG_PAIRS.items()}
_SW_ON = 'class="px-2 sm:px-2.5 md:px-3 py-1.5 rounded-full bg-blue-700 text-white"'
_SW_OFF = 'class="px-2 sm:px-2.5 md:px-3 py-1.5 rounded-full text-blue-900 hover:bg-white transition"'


def lang_switch_html(rel, lang):
    rel = rel.replace("\\", "/")
    en = HI_TO_EN.get(rel, "index.html") if lang == "hi" else rel
    hi = rel if lang == "hi" else LANG_PAIRS.get(rel, "hindi.html")
    en_href = "/" if en == "index.html" else en
    if lang == "hi":
        en_part = f'<a href="{en_href}" hreflang="en" lang="en" {_SW_OFF}>EN</a>'
        hi_part = f'<span aria-current="true" lang="hi" {_SW_ON}>हिंदी</span>'
    else:
        en_part = f'<span aria-current="true" {_SW_ON}>EN</span>'
        hi_part = f'<a href="{hi}" hreflang="hi" lang="hi" {_SW_OFF}>हिंदी</a>'
    return ('<!-- lang-switch --><div class="flex items-center rounded-full border border-blue-200 bg-blue-50 p-0.5 text-xs md:text-sm font-bold" '
            f'role="group" aria-label="Language / भाषा">{en_part}{hi_part}</div><!-- /lang-switch -->')


def set_lang_switch(header, rel, lang="en"):
    """Point the header toggle at this page's other-language version (paths are relative to the site root;
    page() relinks them for pages inside folders)."""
    a, b = header.index("<!-- lang-switch -->"), header.index("<!-- /lang-switch -->") + len("<!-- /lang-switch -->")
    return header[:a] + lang_switch_html(rel, lang) + header[b:]


# ------------------------------------------------------------------ structured data shared by every builder
ORG_ID = BASE + "#organization"
TRADE_PAGES = [("ITI Fitter", "fitter.html"), ("ITI Electrician", "electrician.html"), ("ITI Sewing Technology", "sewing.html"), ("ITI COPA (Computer)", "copa.html")]
ORG_SCHEMA = {
    "@context": "https://schema.org",
    "@type": ["EducationalOrganization", "LocalBusiness"],
    "@id": ORG_ID,
    "name": "Subh Sneh Private ITI",
    "alternateName": ["Subh Sneh ITI", "SUBH SNEH I.T.I.", "Subh Sneh Pvt. Industrial Training Institute", "शुभ स्नेह प्राइवेट आईटीआई"],
    "url": BASE,
    "logo": {"@type": "ImageObject", "url": BASE + "image/logo.webp", "width": 400, "height": 400},
    "image": [BASE + "image/building-1600.webp", BASE + "image/og-image.jpg"],
    "description": ("Subh Sneh Private ITI is a private Industrial Training Institute (ITI) in Govind Nagar, Kanpur, Uttar Pradesh, "
                    "running since 2012. It offers the NCVT-approved Fitter and Electrician trades and Sewing Technology, with COPA through "
                    "a partner ITI. All trades are open to girls and boys, with a placement cell and UP Government scholarship support. "
                    "NCVT MIS ITI code: PU09002115. UP SCVT ITI code: 2728."),
    "foundingDate": "2012",
    "telephone": "+91-8840315353",
    "email": "subhsnehiti@gmail.com",
    "address": {"@type": "PostalAddress", "streetAddress": "126/28, S Block, Govind Nagar, near Nandlal Chauraha",
                "addressLocality": "Kanpur", "addressRegion": "Uttar Pradesh", "postalCode": "208006", "addressCountry": "IN"},
    "hasMap": MAPS,
    "areaServed": [{"@type": "City", "name": "Kanpur"}, {"@type": "State", "name": "Uttar Pradesh"}],
    "identifier": [{"@type": "PropertyValue", "propertyID": "NCVT MIS ITI code", "value": "PU09002115"},
                   {"@type": "PropertyValue", "propertyID": "UP SCVT ITI code", "value": "2728"}],
    "contactPoint": [
        {"@type": "ContactPoint", "contactType": "admissions", "telephone": "+91-8840315353", "email": "subhsnehiti@gmail.com",
         "availableLanguage": ["English", "Hindi"], "areaServed": "IN"},
        {"@type": "ContactPoint", "contactType": "customer support", "telephone": "+91-7668045002", "availableLanguage": ["English", "Hindi"], "areaServed": "IN"}],
    "knowsAbout": ["ITI Fitter trade", "ITI Electrician trade", "Sewing Technology", "COPA (Computer Operator and Programming Assistant)",
                   "Vocational training", "Apprenticeship", "NCVT National Trade Certificate"],
    "hasOfferCatalog": {"@type": "OfferCatalog", "name": "ITI trades at Subh Sneh Private ITI",
                        "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Course", "name": n, "url": BASE + u}} for n, u in TRADE_PAGES]},
    "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                                   "opens": "10:00", "closes": "17:30"}],
    "sameAs": ["https://www.google.com/search?kgmid=/g/11byyh1b96",
               "https://www.justdial.com/Kanpur/Subh-Sneh-Iti-Near-Nandlal-Chauraha-Govind-Nagar/0512PX512-X512-190604143758-P7F7_BZDET",
               "https://www.sulekha.com/subh-sneh-iti-govind-nagar-kanpur-contact-address"],
}
WEBSITE_SCHEMA = {"@context": "https://schema.org", "@type": "WebSite", "@id": BASE + "#website", "name": "Subh Sneh Private ITI",
                  "alternateName": ["Subh Sneh ITI", "subhsnehiti.com"], "url": BASE, "inLanguage": ["en", "hi"], "publisher": {"@id": ORG_ID}}
PROVIDER = {"@type": "EducationalOrganization", "@id": ORG_ID, "name": "Subh Sneh Private ITI", "url": BASE}


def course_schema(rel, name, description, duration, prerequisites, credential, teaches, lang="en"):
    """Course + CourseInstance for a trade page. duration is ISO 8601 (P1Y, P2Y)."""
    return {"@context": "https://schema.org", "@type": "Course", "@id": BASE + rel + "#course", "name": name, "description": description,
            "url": BASE + rel, "inLanguage": lang, "provider": PROVIDER, "timeRequired": duration, "coursePrerequisites": prerequisites,
            "educationalCredentialAwarded": credential, "educationalLevel": "Vocational (ITI)", "teaches": teaches,
            "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Onsite", "inLanguage": ["hi", "en"],
                                  "location": {"@type": "Place", "name": "Subh Sneh Private ITI", "address": ORG_SCHEMA["address"]}}}


def og_image_for(root, src):
    """Absolute URL of a JPEG version of a page photo for link previews (WhatsApp and others do not show WebP/AVIF reliably).
    The JPEG is made once in image/og/ with macOS sips."""
    if src.startswith("http"):
        return src
    if src.lower().endswith((".jpg", ".jpeg", ".png")):
        return BASE + src
    import subprocess
    out = "image/og/" + os.path.splitext(os.path.basename(src))[0] + ".jpg"
    dst = os.path.join(root, out)
    if not os.path.exists(dst):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "80", "-Z", "1200", os.path.join(root, src), "--out", dst],
                       capture_output=True, check=True)
    return BASE + out


def head_meta(lang, og_image):
    """Sharing and robots tags added to every indexable page head."""
    return (f'\n<meta property="og:locale" content="{"hi_IN" if lang == "hi" else "en_IN"}">'
            f'\n<meta property="og:image" content="{og_image}">'
            '\n<meta name="twitter:card" content="summary_large_image">')


def wa_url(lang="en"):
    return f"https://wa.me/{WA_NUMBER}?text={WA_TEXT[lang]}"


def wa_icon(cls="w-5 h-5"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{WA_PATH}"/></svg>'


def contact_bar(lang="en", form=None):
    """Phones: Call | WhatsApp | Apply bar fixed at the bottom. Desktop: a floating WhatsApp button."""
    L = LABELS[lang]
    form = form or FORM
    return f"""
<div class="fixed bottom-0 inset-x-0 z-40 lg:hidden grid grid-cols-3 text-sm shadow-[0_-6px_18px_rgba(0,0,0,0.15)]">
    <a href="tel:+918840315353" class="flex items-center justify-center gap-1.5 bg-blue-900 text-white font-bold py-4">{ic("phone", "w-5 h-5")}{L["call_short"]}</a>
    <a href="{wa_url(lang)}" target="_blank" rel="noopener" class="flex items-center justify-center gap-1.5 bg-green-700 text-white font-bold py-4">{wa_icon()}WhatsApp</a>
    <a href="{form}" class="flex items-center justify-center gap-1.5 bg-red-600 text-white font-bold py-4">{ic("form", "w-5 h-5")}{L["apply_short"]}</a>
</div>
<a href="{wa_url(lang)}" target="_blank" rel="noopener" class="hidden lg:flex fixed bottom-6 right-6 z-40 items-center gap-2 bg-green-700 hover:bg-green-600 text-white font-bold pl-4 pr-5 py-3 rounded-full shadow-2xl shadow-green-900/30 hover:-translate-y-0.5 transition">{wa_icon("w-6 h-6")}{L["wa"]}</a>"""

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
    "book": "M12 6.25v13m0-13C10.83 5.48 9.25 5 7.5 5S4.17 5.48 3 6.25v13C4.17 18.48 5.75 18 7.5 18s3.33.48 4.5 1.25m0-13C13.17 5.48 14.75 5 16.5 5c1.75 0 3.33.48 4.5 1.25v13C19.83 18.48 18.25 18 16.5 18c-1.75 0-3.33.48-4.5 1.25",
    "users": "M17 20h5v-2a3 3 0 00-5.36-1.86M17 20H7m10 0v-2c0-.66-.13-1.28-.36-1.86M7 20H2v-2a3 3 0 015.36-1.86M7 20v-2c0-.66.13-1.28.36-1.86m0 0a5 5 0 019.28 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z",
    "user": "M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z",
    "plus": "M12 4v16m8-8H4",
    "arrow": "M14 5l7 7m0 0l-7 7m7-7H3",
    "map": "M9 20l-5.45-2.72A1 1 0 013 16.38V5.62a1 1 0 011.45-.9L9 7m0 13l6-3m-6 3V7m6 10l4.55 2.28A1 1 0 0021 18.38V7.62a1 1 0 00-.55-.9L15 4m0 13V4m0 0L9 7",
    "calendar": "M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z",
    "star": "M11.05 2.93c.3-.92 1.6-.92 1.9 0l1.52 4.67a1 1 0 00.95.69h4.91c.97 0 1.37 1.24.59 1.81l-3.97 2.89a1 1 0 00-.37 1.12l1.52 4.67c.3.92-.76 1.69-1.54 1.12l-3.97-2.89a1 1 0 00-1.18 0l-3.97 2.89c-.78.57-1.84-.2-1.54-1.12l1.52-4.67a1 1 0 00-.36-1.12L2.07 10.1c-.78-.57-.38-1.81.59-1.81h4.91a1 1 0 00.95-.69l1.52-4.67z",
    "heart": "M4.32 6.32a4.5 4.5 0 000 6.36L12 20.36l7.68-7.68a4.5 4.5 0 00-6.36-6.36L12 7.64l-1.32-1.32a4.5 4.5 0 00-6.36 0z",
    "wifi": "M8.11 16.4a5.5 5.5 0 017.78 0M12 20h.01m-7.08-7.07c3.9-3.91 10.24-3.91 14.14 0M1.39 9.39c5.86-5.86 15.36-5.86 21.22 0",
    "desktop": "M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z",
    "photo": "M4 16l4.59-4.59a2 2 0 012.82 0L16 16m-2-2l1.59-1.59a2 2 0 012.82 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z",
    "music": "M9 19V6l12-3v13M9 19c0 1.1-1.34 2-3 2s-3-.9-3-2 1.34-2 3-2 3 .9 3 2zm12-3c0 1.1-1.34 2-3 2s-3-.9-3-2 1.34-2 3-2 3 .9 3 2zM9 10l12-3",
    "chat": "M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z",
    "megaphone": "M11 5.88V19.24a1.76 1.76 0 01-3.42.59l-2.15-6.15M18 13a3 3 0 100-6M5.44 13.68A4 4 0 017 6h1.83C12.93 6 16.45 4.77 18 3v16c-1.55-1.77-5.07-3-9.17-3H7a3.99 3.99 0 01-1.56-.32z",
    "sun": "M12 3v1m0 16v1m9-9h-1M4 12H3m15.36 6.36l-.7-.7M6.34 6.34l-.7-.7m12.72 0l-.7.7M6.34 17.66l-.7.7M16 12a4 4 0 11-8 0 4 4 0 018 0z",
    "leaf": "M5 21c0-9 6-15 15-16-1 9-7 15-16 16zm0 0l7-7",
    "plug": "M9 2v6m6-6v6M6 8h12v3a6 6 0 01-12 0V8zm6 9v5",
    "download": "M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4",
    "x": "M6 18L18 6M6 6l12 12",
    "search": "M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z",
    "train": "M8 17l-2 4m10-4l2 4M7 3h10a2 2 0 012 2v9a3 3 0 01-3 3H8a3 3 0 01-3-3V5a2 2 0 012-2zm-2 8h14M9 14h.01M15 14h.01",
    "left": "M15 19l-7-7 7-7",
    "right": "M9 5l7 7-7 7",
}


def ic(name, cls="w-6 h-6"):
    return (f'<svg class="{cls}" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" aria-hidden="true">'
            f'<path stroke-linecap="round" stroke-linejoin="round" d="{P[name]}"/></svg>')


class Site:
    def __init__(self, root):
        self.root = root
        home = open(os.path.join(root, "index.html"), encoding="utf-8").read()
        h = home[home.index('    <div class="bg-red-600'):home.index("</header>") + len("</header>")]
        assert h.count('href="#"') == 2
        h = h.replace('href="#"', 'href="/"')
        lo = '            <div class="flex items-center space-x-2 sm:space-x-3 min-w-0">\n                <img src="image/logo.webp"'
        le = 'SCVT: 2728</span></p>\n                </div>\n            </div>'
        assert h.count(lo) == 1 and h.count(le) == 1
        h = h.replace(lo, '            <a href="/" class="flex items-center space-x-2 sm:space-x-3 min-w-0">\n                <img src="image/logo.webp"')
        self.header = h.replace(le, 'SCVT: 2728</span></p>\n                </div>\n            </a>')
        self.footer, self.footer_nomap = footer_variants(home[home.index('<footer class="bg-gray-900'):home.index("</footer>") + len("</footer>")])
        self.style = re.search(r"(?s)<style>.*?</style>", home).group(0)
        self.logos = re.findall(r'<img[^>]*src="(image/CompanyLogo/[^"]+)"[^>]*alt="([^"]*)"', home)

    def meta(self, rel):
        """title, description and AdSense tag currently in the page (set earlier by the SEO pass)."""
        path = os.path.join(self.root, rel)
        if not os.path.exists(path):
            return None, None, ""
        src = open(path, encoding="utf-8").read()
        title = re.search(r"(?s)<title>(.*?)</title>", src).group(1)
        desc = re.search(r'<meta name="description" content="([^"]*)"', src).group(1)
        ads = re.search(r'<script data-ad-client="[^"]+" async src="https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js"></script>', src)
        return title, desc, (ads.group(0) if ads else "")


def relink(html_text, depth):
    """Make relative href/src work from a sub-folder page (e.g. Gallery/)."""
    if not depth:
        return html_text
    up = "../" * depth
    def fix(m):
        attr, q, url = m.group(1), m.group(2), m.group(3)
        if not url or re.match(r"^(https?:|//|/|#|mailto:|tel:|data:|javascript:)", url):
            return m.group(0)
        return f"{attr}={q}{up}{url}{q}"
    return re.sub(r'\b(href|src|data-full)=(["\'])([^"\']*)\2', fix, html_text)


def esc(v):
    return v.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


# ------------------------------------------------------------------ components
def eyebrow(text, dark=False):
    return f'<p class="{"text-yellow-300" if dark else "text-red-600"} uppercase tracking-[0.2em] text-xs md:text-sm font-bold mb-2">{text}</p>'


def heading(eb, title, center=True, dark=False, sub=None, level=2):
    c = "text-center max-w-2xl mx-auto" if center else ""
    sub_html = f'<p class="mt-3 text-lg {"text-blue-100" if dark else "text-gray-600"}">{sub}</p>' if sub else ""
    return (f'<div class="{c} mb-10 md:mb-12 reveal">{eyebrow(eb, dark)}<h{level} class="text-3xl md:text-4xl font-extrabold '
            f'{"text-white" if dark else "text-gray-900"}">{title}</h{level}>{sub_html}</div>')


def section(inner, bg="gray", pad="py-16 md:py-24", narrow=False):
    cls = {"gray": "", "white": "bg-white", "dark": "relative overflow-hidden bg-gradient-to-br from-blue-950 via-blue-900 to-blue-800 text-white"}[bg]
    deco = ('<div class="absolute inset-0 hero-pattern" aria-hidden="true"></div>'
            '<div class="absolute -top-32 right-0 w-96 h-96 bg-red-500/20 rounded-full blur-3xl" aria-hidden="true"></div>') if bg == "dark" else ""
    width = "max-w-4xl" if narrow else ""
    return f'\n<section class="{cls} {pad}">{deco}<div class="relative container mx-auto px-4 {width}">{inner}</div></section>'


def checks(items, color="green"):
    return ('<ul class="space-y-4 text-lg text-gray-700">' + "".join(
        f'<li class="flex gap-3"><span class="mt-1 w-6 h-6 flex-shrink-0 rounded-full bg-{color}-100 text-{color}-700 flex items-center justify-center">{ic("check", "w-4 h-4")}</span><span>{x}</span></li>'
        for x in items) + "</ul>")


def cards(items, cols="sm:grid-cols-2 lg:grid-cols-3"):
    """items: (icon, title, text or '')"""
    out = []
    for i, (icon, title, text) in enumerate(items):
        t = f'<p class="relative text-gray-600 mt-2 leading-relaxed">{text}</p>' if text else ""
        out.append(f"""
        <div class="reveal reveal-d{i % 4} group relative overflow-hidden rounded-2xl border border-gray-100 bg-white p-6 shadow-sm hover:shadow-xl hover:-translate-y-1 hover:border-blue-200 transition duration-300">
            <span class="absolute -right-1 -top-3 text-7xl font-extrabold text-blue-900/5 group-hover:text-red-600/10 transition select-none" aria-hidden="true">{i + 1:02d}</span>
            <span class="relative w-14 h-14 rounded-2xl bg-gradient-to-br from-blue-600 to-blue-900 text-white flex items-center justify-center mb-4 group-hover:from-red-500 group-hover:to-red-700 group-hover:rotate-6 transition duration-300">{ic(icon)}</span>
            <h3 class="relative font-extrabold text-gray-900 text-lg md:text-xl leading-snug">{title}</h3>{t}
        </div>""")
    return f'<div class="grid grid-cols-1 {cols} gap-4 md:gap-6">{"".join(out)}</div>'


def chips(items, icon="check", color="blue"):
    return ('<ul class="grid grid-cols-2 md:grid-cols-3 gap-2 md:gap-3">' + "".join(
        f'<li class="flex items-center gap-2 bg-white rounded-xl border border-gray-100 shadow-sm px-3 md:px-4 py-3 text-sm md:text-base font-semibold text-gray-800 hover:border-{color}-300 hover:shadow-md transition"><span class="text-{color}-600 flex-shrink-0">{ic(icon, "w-5 h-5")}</span>{x}</li>'
        for x in items) + "</ul>")


def steps(items):
    """Vertical numbered steps: (title, text)"""
    out = []
    for i, (t, d) in enumerate(items):
        dd = f'<p class="text-gray-600 mt-1">{d}</p>' if d else ""
        out.append(f'<li class="reveal relative flex gap-4 md:gap-5 items-start"><span class="relative z-10 flex-shrink-0 w-12 h-12 md:w-14 md:h-14 rounded-full bg-gradient-to-br from-blue-700 to-blue-950 text-white text-lg md:text-xl font-extrabold flex items-center justify-center ring-8 ring-gray-50 shadow-lg">{i + 1}</span>'
                   f'<div class="flex-1 bg-white rounded-2xl shadow-md p-4 md:p-5"><p class="font-extrabold text-blue-900 text-lg">{t}</p>{dd}</div></li>')
    return ('<ol class="relative space-y-4 before:absolute before:left-6 md:before:left-7 before:top-4 before:bottom-4 before:w-1 before:rounded-full before:bg-gradient-to-b before:from-blue-300 before:to-red-300">'
            + "".join(out) + "</ol>")


def stats(items, dark=False):
    """items: (number, label)"""
    box = "bg-white/10 border border-white/20 backdrop-blur" if dark else "bg-white shadow-xl border-b-4 border-red-600"
    num = "text-yellow-300" if dark else "text-blue-900"
    lab = "text-blue-100" if dark else "text-gray-500"
    return ('<div class="grid grid-cols-2 lg:grid-cols-4 gap-4 md:gap-6">' + "".join(
        f'<div class="reveal reveal-d{i} {box} rounded-2xl p-5 md:p-6 text-center hover:-translate-y-1 transition duration-300"><p class="text-3xl md:text-5xl font-extrabold {num}">{n}</p><p class="mt-1 text-xs md:text-sm uppercase tracking-wider {lab}">{l}</p></div>'
        for i, (n, l) in enumerate(items)) + "</div>")


def img_text(img, alt, inner, w=None, h=None, reverse=False):
    wh = f' width="{w}" height="{h}"' if w else ""
    pic = (f'<div class="reveal reveal-d2 relative {"lg:order-first" if reverse else ""}"><div class="absolute -inset-2 md:-inset-5 bg-gradient-to-br from-blue-100 to-red-100 rounded-3xl -rotate-1 md:-rotate-2" aria-hidden="true"></div>'
           f'<img src="{img}" alt="{alt}"{wh} loading="lazy" class="relative w-full h-auto rounded-2xl shadow-2xl"></div>')
    return f'<div class="grid lg:grid-cols-2 gap-12 items-center"><div class="reveal">{inner}</div>{pic}</div>'


def photos(items, cols="grid-cols-2 md:grid-cols-4"):
    return f'<div class="grid {cols} gap-4">' + "".join(f"""
        <figure class="reveal reveal-d{i % 4} group relative overflow-hidden rounded-2xl shadow-lg aspect-[4/3] bg-gray-200">
            <img src="{src}" alt="{cap}" loading="lazy" class="w-full h-full object-cover group-hover:scale-110 transition duration-700">
            <figcaption class="absolute inset-x-0 bottom-0 bg-gradient-to-t from-black/75 to-transparent text-white text-sm font-semibold px-4 pt-10 pb-3">{cap}</figcaption>
        </figure>""" for i, (src, cap) in enumerate(items)) + "</div>"


def events(items):
    """items: (day, month, title, text, image)"""
    return '<div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">' + "".join(f"""
        <article class="reveal reveal-d{i % 3} group bg-white rounded-2xl shadow-md hover:shadow-2xl overflow-hidden hover:-translate-y-1 transition duration-300">
            <div class="relative aspect-[16/10] overflow-hidden bg-gray-200">
                <img src="{img}" alt="{title} at Subh Sneh ITI" loading="lazy" class="w-full h-full object-cover group-hover:scale-110 transition duration-700">
                <span class="absolute top-3 left-3 bg-red-600 text-white rounded-xl px-3 py-1.5 text-center shadow-lg leading-none"><span class="block text-xl font-extrabold">{d}</span><span class="block text-xs uppercase tracking-wider">{m}</span></span>
            </div>
            <div class="p-5"><h3 class="font-extrabold text-lg text-gray-900 group-hover:text-blue-800 transition">{title}</h3><p class="text-gray-600 mt-2">{text}</p></div>
        </article>""" for i, (d, m, title, text, img) in enumerate(items)) + "</div>"


def quotes(items):
    """items: (quote, name, role, photo)"""
    return '<div class="grid md:grid-cols-2 gap-6">' + "".join(f"""
        <figure class="reveal reveal-d{i} relative bg-white rounded-3xl shadow-xl p-7 md:p-8 border-t-4 border-blue-800">
            <span class="absolute right-6 top-2 text-8xl leading-none font-extrabold text-blue-900/10 select-none" aria-hidden="true">&ldquo;</span>
            <blockquote class="relative text-lg text-gray-700 italic leading-relaxed">{q}</blockquote>
            <figcaption class="flex items-center gap-4 mt-6"><img src="{ph}" alt="{n}" loading="lazy" class="w-16 h-16 rounded-full object-cover ring-4 ring-blue-100"><span><span class="block font-extrabold text-gray-900">{n}</span><span class="block text-sm text-red-600 font-semibold">{r}</span></span></figcaption>
        </figure>""" for i, (q, n, r, ph) in enumerate(items)) + "</div>"


def faq(items):
    return '<div class="space-y-4">' + "".join(f"""
        <details class="reveal group bg-white rounded-2xl shadow-sm border border-gray-100 p-5 md:p-6 open:shadow-lg open:border-blue-200 transition"{" open" if i == 0 else ""}>
            <summary class="flex items-center justify-between gap-4 cursor-pointer font-bold text-lg text-gray-900"><span>{q}</span>
                <span class="flex-shrink-0 w-9 h-9 rounded-full bg-blue-50 text-blue-800 flex items-center justify-center group-open:rotate-45 group-open:bg-red-600 group-open:text-white transition">{ic("plus", "w-5 h-5")}</span></summary>
            <p class="mt-3 text-gray-700 leading-relaxed">{a}</p>
        </details>""" for i, (q, a) in enumerate(items)) + "</div>"


def faq_schema(items):
    clean = lambda t: re.sub(r"<[^>]+>", "", re.sub(r"&[a-z#0-9]+;", lambda m: {"&#8377;": "Rs ", "&ndash;": "-", "&amp;": "&", "&rsquo;": "'"}.get(m.group(0), ""), t))
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": clean(q), "acceptedAnswer": {"@type": "Answer", "text": clean(a)}} for q, a in items]}


def logos_strip(site, title="Companies where our trainees are placed", lang="en"):
    li = "".join(f'<li class="flex-shrink-0 flex items-center justify-center h-16 w-36 px-3 bg-white rounded-xl border border-gray-100 shadow-sm"><img src="{s}" alt="{a}" loading="lazy" class="max-h-10 max-w-full object-contain hover:scale-110 transition duration-300"></li>' for s, a in site.logos)
    dup = li.replace('alt="', 'aria-hidden="true" alt="')
    return (f'\n<section class="bg-white py-14 md:py-16"><div class="container mx-auto px-4 text-center mb-8 reveal">{eyebrow(LABELS[lang]["eyebrow_place"])}'
            f'<h2 class="text-2xl md:text-3xl font-extrabold text-gray-900">{title}</h2></div>'
            f'<div class="marquee overflow-hidden"><ul class="marquee-track flex gap-5 py-2">{li}{dup}</ul></div></section>')


def cta(title, text=None, lang="en", form=None):
    L = LABELS[lang]
    form = form or FORM
    text = text or f"Visit us at {ADDRESS}, or call 8840315353, 7668045002 or 6388880489."
    return f"""
<section class="container mx-auto px-4 py-16 md:py-24">
    <div class="reveal relative overflow-hidden rounded-3xl bg-gradient-to-r from-red-600 via-red-600 to-red-700 text-white p-8 md:p-14 shadow-2xl">
        <div class="absolute -right-16 -top-16 w-72 h-72 rounded-full bg-white/10" aria-hidden="true"></div>
        <div class="absolute right-24 -bottom-24 w-56 h-56 rounded-full bg-yellow-300/20" aria-hidden="true"></div>
        <div class="relative grid lg:grid-cols-3 gap-8 items-center">
            <div class="lg:col-span-2"><h2 class="text-3xl md:text-4xl font-extrabold mb-3">{title}</h2>
                <p class="text-white text-lg flex items-start gap-2">{ic("pin", "w-6 h-6 flex-shrink-0")}<span>{text}</span></p></div>
            <div class="flex flex-col sm:flex-row lg:flex-col gap-3">
                <a href="{form}" class="btn-shine inline-flex items-center justify-center gap-2 bg-white text-red-700 font-extrabold px-6 py-3.5 rounded-xl shadow-lg hover:-translate-y-0.5 transition">{ic("form", "w-5 h-5")}{L["apply"]}</a>
                <a href="tel:+918840315353" class="inline-flex items-center justify-center gap-2 bg-blue-950 text-white font-bold px-6 py-3.5 rounded-xl shadow-lg hover:bg-blue-900 hover:-translate-y-0.5 transition">{ic("phone", "w-5 h-5")}{L["call"]}</a>
                <a href="{MAPS}" target="_blank" rel="noopener" class="inline-flex items-center justify-center gap-2 border-2 border-white/70 text-white font-bold px-6 py-3 rounded-xl hover:bg-white/10 transition">{ic("map", "w-5 h-5")}{L["directions"]}</a>
            </div>
        </div>
    </div>
</section>"""



# ------------------------------------------------------------------ location: route map + Google map (contact page and homepage)
def route_map_figure():
    return f"""
<figure id="route-map" class="reveal max-w-6xl mx-auto scroll-mt-24">
    <a href="image/location-map.webp" target="_blank" rel="noopener" class="block rounded-2xl overflow-hidden shadow-xl bg-white ring-1 ring-gray-200 hover:ring-blue-300 transition">
        <img src="image/location-map.webp" width="1800" height="1200" loading="lazy" decoding="async" class="w-full h-auto" alt="{MAP_ALT}"></a>
    <figcaption class="flex flex-wrap items-center justify-center gap-3 mt-5">
        <a href="downloads/subh-sneh-iti-location-map.jpg" download class="inline-flex items-center gap-2 bg-blue-800 hover:bg-blue-900 text-white font-bold px-5 py-3 rounded-xl shadow">{ic("download", "w-5 h-5")}Download map (for WhatsApp or print)</a>
        <a href="image/location-map.webp" target="_blank" rel="noopener" class="inline-flex items-center gap-2 bg-white text-blue-900 border-2 border-blue-200 hover:border-blue-400 font-bold px-5 py-2.5 rounded-xl">{ic("search", "w-5 h-5")}Open full size</a>
    </figcaption>
</figure>"""


def google_map_card(title_tag="h3"):
    def row(icon, top, sub):
        return (f'<li class="flex gap-3"><span class="mt-0.5 w-10 h-10 flex-shrink-0 rounded-xl bg-white/10 ring-1 ring-white/15 flex items-center justify-center">{ic(icon, "w-5 h-5 text-yellow-300")}</span>'
                f'<span><strong class="block text-white">{top}</strong><span class="block text-sm text-blue-200">{sub}</span></span></li>')
    return f"""
<div id="google-map" class="reveal grid lg:grid-cols-5 overflow-hidden rounded-3xl bg-white shadow-2xl ring-1 ring-gray-200 scroll-mt-24">
    <div class="lg:col-span-3 relative h-80 md:h-[26rem] lg:h-auto lg:min-h-[30rem] bg-gray-100">
        <iframe title="Google Map: Subh Sneh ITI, 126/28 S Block, Govind Nagar, Kanpur" src="{GMAP_EMBED}" class="absolute inset-0 w-full h-full" style="border:0" loading="lazy" allowfullscreen referrerpolicy="no-referrer-when-downgrade"></iframe>
    </div>
    <div class="lg:col-span-2 relative overflow-hidden bg-gradient-to-br from-blue-950 via-blue-900 to-blue-800 text-white p-6 md:p-8">
        <div class="absolute inset-0 hero-pattern" aria-hidden="true"></div>
        <div class="absolute -right-20 -bottom-20 w-64 h-64 rounded-full bg-red-500/25 blur-3xl" aria-hidden="true"></div>
        <div class="relative">
            <div class="flex items-center gap-3"><img src="image/logo.webp" alt="" width="56" height="56" loading="lazy" class="w-14 h-14 flex-shrink-0">
                <div><{title_tag} class="text-xl md:text-2xl font-extrabold leading-tight">Subh Sneh Private ITI</{title_tag}><p class="text-yellow-300 text-sm font-semibold">On Google Maps &middot; Govind Nagar, Kanpur</p></div></div>
            <ul class="mt-6 space-y-4">
                {row("pin", "126/28 S Block, Govind Nagar, Kanpur 208006", "Near Nandlal Chauraha: turn left at the Indian Oil petrol pump")}
                {row("clock", "Monday to Saturday", "10:00 AM to 5:30 PM")}
                {row("train", "Govindpuri station 1.2 km", "Baradevi metro 1.6 km &middot; Kanpur Central 5 km")}
            </ul>
            <div class="grid grid-cols-2 gap-3 mt-7">
                <a href="{DIRECTIONS}" target="_blank" rel="noopener" class="btn-shine col-span-2 inline-flex items-center justify-center gap-2 bg-red-600 hover:bg-red-500 text-white font-extrabold px-5 py-3.5 rounded-xl shadow-lg shadow-red-900/30 transition">{ic("map", "w-5 h-5")}Get directions</a>
                <a href="tel:+918840315353" class="inline-flex items-center justify-center gap-2 bg-white text-blue-900 hover:bg-blue-50 font-bold px-3 py-3 rounded-xl transition">{ic("phone", "w-5 h-5")}8840315353</a>
                <a href="{wa_url()}" target="_blank" rel="noopener" class="inline-flex items-center justify-center gap-2 bg-green-600 hover:bg-green-500 text-white font-bold px-3 py-3 rounded-xl transition">{wa_icon()}{WA_DISPLAY}</a>
            </div>
            <a href="{GREVIEWS}" target="_blank" rel="noopener" class="inline-flex items-center gap-2 mt-6 text-yellow-300 hover:text-white font-semibold transition">{ic("star", "w-5 h-5")}Read our Google reviews</a>
        </div>
    </div>
</div>"""

def related(items, title="Explore more"):
    """items: (href, title, subtitle, icon)"""
    return (f'\n<section class="container mx-auto px-4 pb-16 md:pb-24"><h2 class="text-2xl md:text-3xl font-extrabold text-gray-900 mb-6 reveal">{title}</h2>'
            '<div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-4 md:gap-5">' + "".join(f"""
        <a href="{h}" class="reveal group flex items-center gap-4 bg-white rounded-2xl shadow-md hover:shadow-xl p-4 md:p-5 hover:-translate-y-1 transition duration-300">
            <span class="w-12 h-12 flex-shrink-0 rounded-xl bg-blue-50 text-blue-800 flex items-center justify-center group-hover:bg-red-600 group-hover:text-white transition">{ic(i)}</span>
            <span class="flex-1"><span class="block text-lg font-extrabold text-blue-900">{t}</span><span class="block text-sm text-gray-600">{s}</span></span>
            <span class="text-red-600 group-hover:translate-x-1 transition">{ic("arrow")}</span>
        </a>""" for h, t, s, i in items) + "</div></section>")


def hero(word_crumb, crumbs, eb, h1, lead, img=None, badges=(), overlap=False, floats=(), lang="en", form=None):
    L = LABELS[lang]
    form = form or FORM
    """crumbs: [(name, href)] excluding the current page; word_crumb: current page name."""
    crumb = " ".join(f'<a href="{h}" class="inline-block py-1 px-1 -mx-1 hover:text-white transition">{n}</a> <span class="mx-1">&rsaquo;</span>' if h else f'{n} <span class="mx-1">&rsaquo;</span>' for n, h in crumbs)
    bdg = "".join(f'<span class="inline-flex items-center gap-1.5 bg-white/10 border border-white/20 backdrop-blur px-3 py-1 rounded-full text-sm font-semibold">{b}</span>' for b in badges)
    pb = "pb-28 md:pb-40" if overlap else "pb-20 md:pb-28"
    text = f"""
        <div>
            <nav aria-label="Breadcrumb" class="text-sm text-blue-200 mb-5 hero-in">{crumb} <span class="text-white font-semibold">{word_crumb}</span></nav>
            {f'<div class="flex flex-wrap gap-2 mb-4 hero-in">{bdg}</div>' if bdg else ""}
            {eyebrow(eb, dark=True)}
            <h1 class="text-4xl md:text-6xl font-extrabold leading-tight mb-5 hero-in hero-in-2">{h1}</h1>
            <p class="text-lg md:text-xl text-blue-100 leading-relaxed mb-8 max-w-xl hero-in hero-in-3">{lead}</p>
            <div class="flex flex-wrap gap-3 hero-in hero-in-4">
                <a href="{form}" class="btn-shine inline-flex items-center gap-2 bg-red-600 hover:bg-red-500 text-white font-bold px-6 py-3.5 rounded-xl shadow-lg shadow-red-900/40 hover:-translate-y-0.5 transition">{ic("form", "w-5 h-5")}{L["apply"]}</a>
                <a href="tel:+918840315353" class="inline-flex items-center gap-2 bg-white text-blue-900 font-bold px-6 py-3.5 rounded-xl shadow-lg hover:bg-blue-50 hover:-translate-y-0.5 transition">{ic("phone", "w-5 h-5")}{L["call"]}</a>
            </div>
        </div>"""
    pic = ""
    if img:
        src, alt, w, h = img
        fl = ""
        for k, (icon, a, b) in enumerate(floats):
            pos = "-bottom-6 -left-3 md:-left-8 bg-white text-gray-900 animate-float" if k == 0 else "-top-5 -right-2 md:-right-6 bg-red-600 text-white animate-float-slow"
            iconbox = "bg-blue-900 text-white" if k == 0 else "bg-white/20"
            sub = "text-gray-500" if k == 0 else "text-white"
            fl += (f'<div class="absolute {pos} rounded-2xl shadow-2xl px-4 py-3 flex items-center gap-3"><span class="w-11 h-11 rounded-xl {iconbox} flex items-center justify-center">{ic(icon)}</span>'
                   f'<span><span class="block font-extrabold text-lg leading-tight">{a}</span><span class="block text-xs {sub}">{b}</span></span></div>')
        pic = f"""
        <div class="relative max-w-lg mx-auto w-full hero-in hero-in-3">
            <div class="absolute -inset-3 bg-gradient-to-tr from-red-500 to-yellow-400 rounded-3xl rotate-3 opacity-80" aria-hidden="true"></div>
            <div class="relative rounded-3xl overflow-hidden shadow-2xl ring-4 ring-white/20">
                <img src="{src}" alt="{alt}" width="{w}" height="{h}" fetchpriority="high" class="w-full h-64 md:h-[24rem] object-cover">
                <div class="absolute inset-0 bg-gradient-to-t from-blue-950/50 via-transparent to-transparent" aria-hidden="true"></div>
            </div>{fl}
        </div>"""
    grid = "grid lg:grid-cols-2 gap-12 items-center" if img else "max-w-3xl"
    return f"""
<section class="relative overflow-hidden text-white">
    <div class="absolute inset-x-0 top-0 bottom-2 bg-gradient-to-br from-blue-950 via-blue-900 to-blue-700" aria-hidden="true"></div>
    <div class="absolute inset-x-0 top-0 bottom-2 hero-pattern" aria-hidden="true"></div>
    <div class="absolute -top-24 -right-24 w-96 h-96 bg-red-500/30 rounded-full blur-3xl" aria-hidden="true"></div>
    <div class="absolute -bottom-40 -left-24 w-[28rem] h-[28rem] bg-sky-400/20 rounded-full blur-3xl" aria-hidden="true"></div>
    <div class="relative container mx-auto px-4 pt-8 md:pt-14 {pb} {grid}">{text}{pic}
    </div>
    <svg class="absolute -bottom-px left-0 w-full h-12 md:h-20 text-gray-50" viewBox="0 0 1440 80" preserveAspectRatio="none" aria-hidden="true"><path fill="currentColor" d="M0,48 C240,84 480,84 720,58 C960,32 1200,14 1440,38 L1440,80 L0,80 Z"/></svg>
</section>"""


def overlap(inner):
    return f'\n<section class="relative z-10 -mt-16 md:-mt-24 container mx-auto px-4">{inner}</section>'


GALLERY_JS = """<script>
(function () {
    var items = Array.prototype.slice.call(document.querySelectorAll('[data-lightbox]'));
    if (!items.length) return;
    var box = document.getElementById('lightbox'), img = box.querySelector('img'), cap = box.querySelector('[data-cap]'), idx = 0;
    function show(i) { idx = (i + items.length) % items.length; img.src = items[idx].getAttribute('data-full'); img.alt = items[idx].querySelector('img').alt; cap.textContent = (idx + 1) + ' / ' + items.length; }
    function open(i) { show(i); box.classList.remove('hidden'); box.classList.add('flex'); document.body.style.overflow = 'hidden'; }
    function close() { box.classList.add('hidden'); box.classList.remove('flex'); document.body.style.overflow = ''; img.src = ''; }
    items.forEach(function (el, i) { el.addEventListener('click', function () { open(i); }); });
    box.querySelector('[data-close]').addEventListener('click', close);
    box.querySelector('[data-prev]').addEventListener('click', function (e) { e.stopPropagation(); show(idx - 1); });
    box.querySelector('[data-next]').addEventListener('click', function (e) { e.stopPropagation(); show(idx + 1); });
    box.addEventListener('click', function (e) { if (e.target === box) close(); });
    document.addEventListener('keydown', function (e) {
        if (box.classList.contains('hidden')) return;
        if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') show(idx - 1); if (e.key === 'ArrowRight') show(idx + 1);
    });
})();
</script>"""

LIGHTBOX = f"""
<div id="lightbox" class="hidden fixed inset-0 z-[70] bg-black/90 items-center justify-center p-4" role="dialog" aria-modal="true" aria-label="Photo viewer">
    <img src="" alt="" class="max-h-[85vh] max-w-full rounded-xl shadow-2xl">
    <button type="button" data-close class="absolute top-4 right-4 w-12 h-12 rounded-full bg-white/15 hover:bg-white/30 text-white flex items-center justify-center" aria-label="Close">{ic("x")}</button>
    <button type="button" data-prev class="absolute left-2 md:left-6 top-1/2 -translate-y-1/2 w-12 h-12 rounded-full bg-white/15 hover:bg-white/30 text-white flex items-center justify-center" aria-label="Previous photo">{ic("left")}</button>
    <button type="button" data-next class="absolute right-2 md:right-6 top-1/2 -translate-y-1/2 w-12 h-12 rounded-full bg-white/15 hover:bg-white/30 text-white flex items-center justify-center" aria-label="Next photo">{ic("right")}</button>
    <p data-cap class="absolute bottom-4 left-1/2 -translate-x-1/2 text-white/80 text-sm"></p>
</div>"""

BASE_JS = """<script>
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


def page(site, rel, crumbs, body, title=None, desc=None, schema=(), gallery=False, lang="en", extra_head="", noindex=False, og_image=None, footer_map=True):
    L = LABELS[lang]
    """crumbs: [(name, url)] from Home to the current page (url None for the current one)."""
    t0, d0, ads = site.meta(rel)
    title, desc = title or t0, desc or d0
    url = BASE + rel
    items, pos = [], 1
    for name, link in crumbs:
        if link is None and name != crumbs[-1][0]:
            continue
        items.append({"@type": "ListItem", "position": pos, "name": re.sub(r"<[^>]+>", "", name), "item": link or url}); pos += 1
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}] + list(schema)
    sticky = contact_bar(lang)
    if not og_image:  # the page's main (hero) photo makes a better WhatsApp/Facebook preview than the generic image
        m = re.search(r'<img src="([^"]+)"[^>]*fetchpriority="high"', body)
        og_image = og_image_for(site.root, m.group(1)) if m else BASE + "image/og-image.jpg"
    robots = "noindex, nofollow" if noindex else "index, follow, max-image-preview:large"
    html_doc = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">{extra_head}
<meta name="robots" content="{robots}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Subh Sneh Private ITI">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">{head_meta(lang, og_image)}
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#172554">
<link rel="shortcut icon" href="favicon.ico">
<link rel="icon" type="image/png" sizes="48x48" href="image/icon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="image/icon-192.png">
<link rel="apple-touch-icon" href="image/icon-180.png">
<script>document.documentElement.classList.add('js');</script>
{ads}
<script type="application/ld+json">
{json.dumps(ld, indent=2)}
</script>
    {site.style}
    <link rel="stylesheet" href="all/site.css?v={CSS_VERSION}">
</head>
<body class="bg-gray-50 text-gray-800 antialiased pb-16 lg:pb-0">

{set_lang_switch(site.header, rel, lang)}

<main>{body}
</main>

{site.footer if footer_map else site.footer_nomap}
{LIGHTBOX if gallery else ""}{sticky}

{BASE_JS}{GALLERY_JS if gallery else ""}
</body>
</html>
"""
    depth = rel.count("/")
    head, sep, rest = html_doc.partition("</head>")
    # relink everything except absolute URLs; canonical/og are absolute so they are untouched
    return relink(head, depth) + sep + relink(rest, depth)
