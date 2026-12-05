"""New pages added on 2026-11-30: Hindi trade pages, career guide articles (English + Hindi), downloads,
results & toppers, and the redesigned fee-payment pages.

Run from the site folder AFTER build_pages.py:   python3 -I _src/build_extra.py .
Then rebuild the CSS. Edit text HERE, not in the generated HTML (it is overwritten).
Payment details (amounts, UPI IDs, QR images, bank details, form links) are copied exactly from the old payment pages.
"""
import csv, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pages import *  # noqa: F401,F403  (site, HOME, helpers, sitekit components)

TODAY = "2026-11-30"
HI_HOME = ("होम", "/")
HI_CRUMB = ("हिंदी", "hindi.html")


def write(rel_path, doc):
    open(os.path.join(ROOT, rel_path), "w", encoding="utf-8").write(doc)
    print(f"built {rel_path} ({len(doc) // 1024} KB)")


def add_to_sitemap(paths):
    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    added = [p for p in paths if f"/{p}<" not in sm]
    for p in added:
        sm = sm.replace("</urlset>", f"  <url><loc>https://subhsnehiti.com/{p}</loc><lastmod>{TODAY}</lastmod></url>\n</urlset>")
    open(sm_path, "w", encoding="utf-8").write(sm)
    if added:
        print(f"sitemap.xml: added {len(added)} pages")


def hreflang(en, hi):
    return (f'\n<link rel="alternate" hreflang="en" href="https://subhsnehiti.com/{en}">'
            f'\n<link rel="alternate" hreflang="hi" href="https://subhsnehiti.com/{hi}">'
            f'\n<link rel="alternate" hreflang="x-default" href="https://subhsnehiti.com/{en}">')


def salary_cards(items):
    return '<div class="grid md:grid-cols-3 gap-5">' + "".join(f"""
        <div class="reveal reveal-d{i} relative overflow-hidden rounded-2xl bg-gradient-to-br from-blue-900 to-blue-700 text-white p-6 shadow-xl hover:-translate-y-1 transition duration-300">
            <div class="absolute -right-8 -top-8 w-28 h-28 rounded-full bg-white/10" aria-hidden="true"></div>
            <p class="relative text-sm uppercase tracking-wider text-blue-100">{label}</p>
            <p class="relative text-3xl md:text-4xl font-extrabold text-yellow-300 mt-1">{RS}{amount}</p>
            <p class="relative text-blue-100 mt-2">{note}</p>
        </div>""" for i, (amount, label, note) in enumerate(items)) + "</div>"


# ====================================================================== Hindi trade pages
SAL_2Y = [("14,000&ndash;20,000", "शुरुआती वेतन", "प्रति माह, कोर्स के बाद; 2+ साल के अनुभव के बाद बढ़ता है"),
          ("12,000&ndash;18,000", "अप्रेंटिसशिप स्टाइपेंड", "प्रति माह, आईटीआई के बाद अप्रेंटिसशिप करने वालों के लिए"),
          ("18,000&ndash;28,000", "सरकारी और बड़ी कंपनियाँ", "प्रति माह, आमतौर पर शुरुआती वेतन")]
ELIG10_HI = ["किसी भी मान्यता प्राप्त बोर्ड से 10वीं पास। यूपी बोर्ड और सीबीएसई दोनों बराबर माने जाते हैं।",
             "एडमिशन आमतौर पर 10वीं के अंकों पर होता है, इसलिए अच्छे प्रतिशत से मदद मिलती है।",
             "10वीं में विज्ञान (साइंस) विषय होना चाहिए।"]
SCH_HI = ("cash", "छात्रवृत्ति सहायता", "उत्तर प्रदेश सरकार की छात्रवृत्ति से सरकारी नियमों के अनुसार लगभग पूरी ट्यूशन फीस की प्रतिपूर्ति होती है।")
GIRLS_HI = ("क्या लड़कियाँ इस ट्रेड में एडमिशन ले सकती हैं?", "हाँ। शुभ स्नेह आईटीआई के सभी ट्रेड लड़कियों और लड़कों दोनों के लिए खुले हैं।")
HOW_HI = ("शुभ स्नेह आईटीआई में एडमिशन कैसे लें?", "8840315353 पर कॉल करें, ऑनलाइन एडमिशन फॉर्म भरें, या 126/28 एस ब्लॉक, गोविंद नगर, कानपुर – 208006 (नंदलाल चौराहे के पास) पर आएँ। एडमिशन 2027-28: जून 2027 से 28 अगस्त 2027 तक।")

HT = {
"fitter-hindi.html": dict(
    en="fitter.html", word="फिटर", icon="wrench",
    title="आईटीआई फिटर कोर्स कानपुर: योग्यता, सैलरी, नौकरी | शुभ स्नेह आईटीआई",
    desc="कानपुर के गोविंद नगर में NCVT मान्यता प्राप्त 2 साल का आईटीआई फिटर कोर्स: 10वीं पास योग्यता, 60 सीटें, सिलेबस, नौकरियाँ, सैलरी और एडमिशन 2027-28 की जानकारी।",
    h1='कानपुर में आईटीआई <span class="text-gradient">फिटर</span> कोर्स',
    lead="10वीं पास छात्रों के लिए NCVT से मान्यता प्राप्त 2 साल का मैकेनिकल ट्रेड। पाइप फिटिंग, मशीन फिटिंग और स्ट्रक्चरल फिटिंग की थ्योरी और वर्कशॉप में हाथ से काम करने का कौशल सीखें।",
    hero=("image/7.webp", "शुभ स्नेह आईटीआई की वर्कशॉप में इंजन पर काम करते फिटर प्रशिक्षु", 1021, 647),
    floats=[("clock", "2 वर्ष", "4 सेमेस्टर"), ("cap", "10वीं पास", "योग्यता")],
    facts=[("clock", "अवधि", "2 वर्ष (4 सेमेस्टर)"), ("cap", "योग्यता", "10वीं पास"), ("wrench", "ट्रेड प्रकार", "मैकेनिकल"), ("users", "सीटें (2026-27)", "60")],
    about_title="आईटीआई फिटर क्या है?",
    about=["आईटीआई फिटर मैकेनिकल शाखा का एक ट्रेड है।",
           "सिलेबस में फिटिंग शामिल है: पाइप फिटिंग, मशीन फिटिंग और स्ट्रक्चरल फिटिंग फिटर के काम के मुख्य क्षेत्र हैं।",
           "फिटिंग औज़ारों से हाथ का काम है, इसलिए इसे सही और सुरक्षित तरीके से करने के लिए शारीरिक रूप से फिट होना ज़रूरी है।",
           "हर सेमेस्टर में थ्योरी और प्रैक्टिकल होता है, और अंत में परीक्षा होती है।"],
    slide=("image/PPTImg/p03.webp", "शुभ स्नेह आईटीआई फिटर ट्रेड: 2 साल का NCVT कोर्स और नौकरियाँ", 1443, 827),
    learn=["पाइप फिटिंग", "मशीन फिटिंग", "स्ट्रक्चरल फिटिंग", "औज़ारों का सुरक्षित उपयोग"],
    path=[("एडमिशन", "10वीं पास। एडमिशन आमतौर पर 10वीं के अंकों के आधार पर होता है।"),
          ("ट्रेनिंग", "2 वर्ष, छह-छह महीने के 4 सेमेस्टर। थ्योरी और वर्कशॉप प्रैक्टिस।"),
          ("परीक्षा", "हर सेमेस्टर के अंत में परीक्षा।"),
          ("करियर", "आईटीआई के बाद नौकरी या अप्रेंटिसशिप।")],
    elig=ELIG10_HI,
    jobs=["फिटर", "मैकेनिकल फिटर", "वेल्डर", "मशीन ऑपरेटर", "लेथ मशीन ऑपरेटर", "टेक्नीशियन", "ट्रेनर", "सुपरवाइज़र (अनुभव के बाद)"],
    govt=["भारतीय रेलवे", "इंडियन ऑयल", "हिंदुस्तान पेट्रोलियम", "NTPC", "SAIL", "GAIL", "BHEL", "BEL (भारत इलेक्ट्रॉनिक्स)", "रक्षा (डिफेंस)", "मैन्युफैक्चरिंग यूनिट", "मशीनरी विभाग", "आईटीआई इंस्ट्रक्टर / ट्रेनर"],
    salary=SAL_2Y,
    gallery=[("Gallery/gallery1/25.jpg", "बेंच वर्क करते प्रशिक्षु"), ("Gallery/Internships/x1.jpg", "इंजन पर सीखते प्रशिक्षु"),
             ("Gallery/gallery1/13.jpg", "लेथ मशीन पर प्रशिक्षु"), ("Gallery/Internships/x5.jpg", "इंजन ट्रेनिंग")],
    why=[("badge", "NCVT मान्यता प्राप्त ट्रेड", "शुभ स्नेह आईटीआई में फिटर NCVT से मान्यता प्राप्त 2 साल का ट्रेड है।"),
         ("wrench", "वर्कशॉप में प्रैक्टिकल", "पाइप, मशीन और स्ट्रक्चरल फिटिंग का प्रैक्टिकल, थ्योरी और हर सेमेस्टर परीक्षा।"),
         ("briefcase", "प्लेसमेंट सहायता", "कैंपस इंटरव्यू और जॉब फेयर: रोजगार मेला 2025 में 25 से अधिक कंपनियाँ आईं।"), SCH_HI],
    faq=[("कानपुर में फिटर के लिए सबसे अच्छा आईटीआई कौन सा है?", "NCVT मान्यता प्राप्त ऐसा आईटीआई चुनें जिसमें अच्छी वर्कशॉप, अनुभवी इंस्ट्रक्टर और जाँचने योग्य प्लेसमेंट रिकॉर्ड हो। शुभ स्नेह प्राइवेट आईटीआई, गोविंद नगर में NCVT मान्यता प्राप्त 2 साल का फिटर ट्रेड, वर्कशॉप ट्रेनिंग, प्लेसमेंट सेल और छात्रवृत्ति सहायता उपलब्ध है। फैसला करने से पहले कैंपस देखें और तुलना करें।"),
         ("आईटीआई फिटर कोर्स कितने साल का है?", "2 साल, छह-छह महीने के 4 सेमेस्टर, हर सेमेस्टर के अंत में परीक्षा।"),
         ("आईटीआई फिटर के लिए कौन आवेदन कर सकता है?", "किसी भी मान्यता प्राप्त बोर्ड (यूपी बोर्ड या सीबीएसई) से 10वीं पास छात्र, जिनके पास 10वीं में विज्ञान विषय रहा हो। एडमिशन आमतौर पर 10वीं के अंकों पर होता है।"),
         ("आईटीआई फिटर के बाद कौन सी नौकरी मिलती है?", "फिटर, मैकेनिकल फिटर, वेल्डर, मशीन ऑपरेटर, लेथ मशीन ऑपरेटर, टेक्नीशियन, ट्रेनर, और अनुभव के बाद सुपरवाइज़र। सरकारी नियोक्ताओं में भारतीय रेलवे, इंडियन ऑयल, NTPC, SAIL, GAIL, BHEL और BEL शामिल हैं।"),
         ("आईटीआई फिटर के बाद सैलरी कितनी मिलती है?", f"शुरुआत में आमतौर पर {RS}14,000&ndash;20,000 प्रति माह। अप्रेंटिसशिप में {RS}12,000&ndash;18,000 प्रति माह स्टाइपेंड, और सरकारी विभागों व बड़ी कंपनियों में आमतौर पर {RS}18,000&ndash;28,000 प्रति माह से शुरुआत।"),
         GIRLS_HI, HOW_HI]),
"electrician-hindi.html": dict(
    en="electrician.html", word="इलेक्ट्रीशियन", icon="bolt",
    title="आईटीआई इलेक्ट्रीशियन कोर्स कानपुर: योग्यता, सैलरी | शुभ स्नेह आईटीआई",
    desc="कानपुर के गोविंद नगर में NCVT मान्यता प्राप्त 2 साल का आईटीआई इलेक्ट्रीशियन कोर्स: 10वीं पास योग्यता, 40 सीटें, सिलेबस, नौकरियाँ, सैलरी और एडमिशन 2027-28।",
    h1='कानपुर में आईटीआई <span class="text-gradient">इलेक्ट्रीशियन</span> कोर्स',
    lead="10वीं पास छात्रों के लिए NCVT से मान्यता प्राप्त 2 साल का ट्रेड। सुरक्षा और वायरिंग से लेकर इलेक्ट्रिकल मशीनों तक, बिजली के काम की प्रैक्टिकल और थ्योरी ट्रेनिंग पाएँ।",
    hero=("Gallery/Internships/x6.jpg", "इलेक्ट्रिकल टेस्ट बोर्ड के साथ इलेक्ट्रीशियन प्रशिक्षु", 672, 896),
    floats=[("clock", "2 वर्ष", "थ्योरी + प्रैक्टिकल"), ("cap", "10वीं पास", "योग्यता")],
    facts=[("clock", "अवधि", "2 वर्ष"), ("cap", "योग्यता", "10वीं पास"), ("bolt", "ट्रेड प्रकार", "इलेक्ट्रिकल"), ("users", "सीटें (2026-27)", "40")],
    about_title="आईटीआई इलेक्ट्रीशियन क्या है?",
    about=["आईटीआई का मतलब है औद्योगिक प्रशिक्षण संस्थान (Industrial Training Institute)। इलेक्ट्रीशियन ट्रेड से बिजली के क्षेत्र का प्रैक्टिकल और थ्योरी ज्ञान मिलता है।",
           "यह इलेक्ट्रीशियन, इलेक्ट्रिकल मशीन ऑपरेटर और वायरमैन जैसी नौकरियों के लिए तैयार करता है।",
           "दो साल में आप प्रोफेशनल स्किल, प्रोफेशनल नॉलेज, इंजीनियरिंग ड्रॉइंग और एम्प्लॉयबिलिटी स्किल पढ़ते हैं।",
           "वर्कशॉप और अन्य गतिविधियाँ आत्मविश्वास बढ़ाने में मदद करती हैं।"],
    slide=("image/PPTImg/p04.webp", "शुभ स्नेह आईटीआई इलेक्ट्रीशियन ट्रेड: 2 साल का NCVT कोर्स और नौकरियाँ", 1433, 817),
    learn=["बुनियादी सुरक्षा", "बेसिक बिजली", "विद्युत धारा के प्रभाव", "वायरिंग सिस्टम", "चुंबकत्व", "इलेक्ट्रिकल मशीनें", "ट्रांसमिशन और डिस्ट्रीब्यूशन", "इंजीनियरिंग ड्रॉइंग"],
    path=[("एडमिशन", "10वीं पास, 10वीं में विज्ञान विषय के साथ।"),
          ("ट्रेनिंग", "2 साल की प्रैक्टिकल और थ्योरी ट्रेनिंग, शुरुआत सुरक्षा से।"),
          ("परीक्षा", "CBT और प्रैक्टिकल परीक्षा।"),
          ("करियर", "नौकरी, अप्रेंटिसशिप, या आईटीआई इंस्ट्रक्टर बनने के लिए CITS।")],
    elig=ELIG10_HI,
    jobs=["इलेक्ट्रीशियन", "वायरमैन", "इलेक्ट्रिकल मशीन ऑपरेटर", "टेक्नीशियन", "सुपरवाइज़र (अनुभव के बाद)", "आईटीआई इंस्ट्रक्टर (CITS के बाद)"],
    govt=["भारतीय रेलवे", "बिजली विभाग", "इंडियन ऑयल", "रक्षा (डिफेंस)", "SAIL", "GAIL", "BHEL", "BEL (भारत इलेक्ट्रॉनिक्स)", "शैक्षणिक संस्थान", "आईटीआई इंस्ट्रक्टर / ट्रेनर"],
    salary=SAL_2Y,
    gallery=[("Gallery/Internships/i13.jpg", "इलेक्ट्रिकल पैनल बोर्ड"), ("Gallery/gallery1/4.jpg", "इलेक्ट्रिकल बोर्ड पर प्रशिक्षु"),
             ("Gallery/gallery1/12.jpg", "लाइटिंग और वायरिंग का अभ्यास"), ("Gallery/gallery1/9.jpg", "इलेक्ट्रिकल ट्रेनिंग बोर्ड")],
    why=[("badge", "NCVT मान्यता प्राप्त ट्रेड", "शुभ स्नेह आईटीआई में इलेक्ट्रीशियन NCVT से मान्यता प्राप्त 2 साल का ट्रेड है।"),
         ("shield", "सुरक्षा पहले", "वायरिंग और मशीनों से पहले ट्रेनिंग बुनियादी सुरक्षा से शुरू होती है।"),
         ("briefcase", "प्लेसमेंट सहायता", "कैंपस इंटरव्यू और जॉब फेयर; टाटा मोटर्स, L&amp;T और होंडा जैसी कंपनियाँ।"), SCH_HI],
    faq=[("कानपुर में इलेक्ट्रीशियन के लिए सबसे अच्छा आईटीआई कौन सा है?", "NCVT मान्यता प्राप्त ऐसा आईटीआई चुनें जिसमें सही इलेक्ट्रिकल लैब, अनुभवी इंस्ट्रक्टर और जाँचने योग्य प्लेसमेंट रिकॉर्ड हो। शुभ स्नेह प्राइवेट आईटीआई, गोविंद नगर में NCVT मान्यता प्राप्त 2 साल का इलेक्ट्रीशियन ट्रेड, सुरक्षा ट्रेनिंग से शुरुआत, प्लेसमेंट सेल और छात्रवृत्ति सहायता उपलब्ध है। फैसला करने से पहले कैंपस देखें और तुलना करें।"),
         ("आईटीआई इलेक्ट्रीशियन कोर्स कितने साल का है?", "2 साल। कोर्स बुनियादी सुरक्षा से शुरू होकर बिजली, वायरिंग सिस्टम, चुंबकत्व, इलेक्ट्रिकल मशीनों और ट्रांसमिशन व डिस्ट्रीब्यूशन तक जाता है।"),
         ("आईटीआई इलेक्ट्रीशियन के लिए कौन आवेदन कर सकता है?", "किसी भी मान्यता प्राप्त बोर्ड (यूपी बोर्ड या सीबीएसई) से 10वीं पास छात्र, जिनके पास 10वीं में विज्ञान विषय रहा हो। एडमिशन आमतौर पर 10वीं के अंकों पर होता है।"),
         ("आईटीआई इलेक्ट्रीशियन के बाद कौन सी नौकरी मिलती है?", "इलेक्ट्रीशियन, वायरमैन, इलेक्ट्रिकल मशीन ऑपरेटर, टेक्नीशियन, और अनुभव के बाद सुपरवाइज़र। आईटीआई इंस्ट्रक्टर बनने के लिए क्राफ्ट इंस्ट्रक्टर ट्रेनिंग स्कीम (CITS) भी कर सकते हैं। सरकारी नियोक्ताओं में भारतीय रेलवे, बिजली विभाग, इंडियन ऑयल, SAIL, GAIL, BHEL और BEL शामिल हैं।"),
         ("आईटीआई इलेक्ट्रीशियन के बाद सैलरी कितनी मिलती है?", f"शुरुआत में आमतौर पर {RS}14,000&ndash;20,000 प्रति माह। अप्रेंटिसशिप में {RS}12,000&ndash;18,000 प्रति माह स्टाइपेंड, और सरकारी विभागों व बड़ी कंपनियों में आमतौर पर {RS}18,000&ndash;28,000 प्रति माह से शुरुआत।"),
         GIRLS_HI, HOW_HI]),
"sewing-hindi.html": dict(
    en="sewing.html", word="सीविंग टेक्नोलॉजी", icon="scissors",
    title="आईटीआई सीविंग टेक्नोलॉजी (सिलाई) कोर्स कानपुर | शुभ स्नेह आईटीआई",
    desc="कानपुर के गोविंद नगर में 1 साल का आईटीआई सीविंग टेक्नोलॉजी (सिलाई) कोर्स: 8वीं पास योग्यता, 40 सीटें, सिलेबस, नौकरियाँ, सैलरी और एडमिशन 2027-28।",
    h1='कानपुर में आईटीआई <span class="text-gradient">सीविंग टेक्नोलॉजी</span> कोर्स',
    lead="8वीं पास छात्रों के लिए कपड़ों की कटाई, सिलाई और स्टिचिंग का 1 साल का वोकेशनल ट्रेड। नाप लेना, कटिंग, सिलाई और सिलाई मशीनें चलाकर अलग-अलग तरह के कपड़े बनाना सीखें।",
    hero=("Gallery/Internships/w6.jpg", "सिलाई मशीनों पर सीविंग टेक्नोलॉजी प्रशिक्षु", 640, 480),
    floats=[("clock", "1 वर्ष", "वोकेशनल कोर्स"), ("cap", "8वीं पास", "योग्यता")],
    facts=[("clock", "अवधि", "1 वर्ष"), ("cap", "योग्यता", "8वीं पास"), ("scissors", "कोर्स प्रकार", "आईटीआई वोकेशनल ट्रेनिंग"), ("users", "सीटें (2026-27)", "40")],
    about_title="आईटीआई सीविंग टेक्नोलॉजी क्या है?",
    about=["सीविंग टेक्नोलॉजी भारत की राष्ट्रीय व्यावसायिक प्रशिक्षण प्रणाली के तहत एक साल का कोर्स है।",
           "इसमें 3 मॉड्यूल हैं: बेसिक ऑपरेशन, गारमेंट कंस्ट्रक्शन और स्पेशल टेक्निक।",
           "आप थ्योरी और प्रैक्टिकल दोनों कक्षाओं में कटिंग और सिलाई सीखते हैं।",
           "उद्देश्य है आपको ऐसा कुशल प्रोफेशनल बनाना जो नाप ले सके, कटिंग और सिलाई कर सके, सही मशीनें चला सके और अलग-अलग तरह की ड्रेस बना सके।"],
    slide=("image/PPTImg/p05.webp", "शुभ स्नेह आईटीआई सीविंग टेक्नोलॉजी ट्रेड: 1 साल का कोर्स और नौकरियाँ", 1440, 817),
    learn=["ट्रेड थ्योरी", "ट्रेड प्रैक्टिकल", "औज़ार और उपकरण", "सिलाई मशीनरी", "रेशे और कपड़े", "ट्रिमिंग सामग्री और एक्सेसरीज़", "गुणवत्ता मानक", "रंग योजना", "मानव शरीर की बनावट", "सिलाई तकनीक"],
    path=[("एडमिशन", "8वीं पास।"),
          ("ट्रेनिंग", "1 साल: बेसिक ऑपरेशन, गारमेंट कंस्ट्रक्शन और स्पेशल टेक्निक।"),
          ("परीक्षा", "CBT और प्रैक्टिकल परीक्षा।"),
          ("करियर", "आईटीआई के बाद नौकरी या अप्रेंटिसशिप।")],
    elig=["किसी भी मान्यता प्राप्त बोर्ड से 8वीं पास।"],
    jobs=["टेलर / ड्रेसमेकर", "सीविंग रूम असिस्टेंट", "पैटर्न कटर", "ड्रेस डिज़ाइनर", "फैशन डिज़ाइनर", "फैब्रिक डिज़ाइनर", "फैब्रिक मशीन ऑपरेटर", "टेक्नीशियन", "ट्रेनर / शिक्षक", "सुपरवाइज़र (अनुभव के बाद)"],
    govt=["भारतीय रेलवे", "रक्षा (डिफेंस)", "मैन्युफैक्चरिंग यूनिट", "आईटीआई इंस्ट्रक्टर / ट्रेनर"],
    salary=[("12,000&ndash;16,000", "शुरुआती वेतन", "प्रति माह, कोर्स के बाद; एक साल या अधिक अनुभव के बाद बढ़ता है"),
            ("9,000&ndash;12,000", "अप्रेंटिसशिप स्टाइपेंड", "प्रति माह, आईटीआई के बाद अप्रेंटिसशिप करने वालों के लिए"),
            ("14,000&ndash;18,000", "सरकारी और बड़ी कंपनियाँ", "प्रति माह, आमतौर पर शुरुआती वेतन")],
    gallery=[("image/9.webp", "सिलाई मशीन रूम"), ("image/10.avif", "सीविंग टेक्नोलॉजी कक्षा"),
             ("Gallery/gallery1/16.jpg", "सीविंग लैब"), ("Gallery/Internships/w6.jpg", "कपड़े सिलते प्रशिक्षु")],
    why=[("scissors", "प्रैक्टिकल सिलाई ट्रेनिंग", "सिलाई मशीनों पर नाप, कटिंग, सिलाई और स्टिचिंग की ट्रेनिंग।"),
         ("cap", "8वीं के बाद प्रवेश", "8वीं पास करने के बाद सीविंग टेक्नोलॉजी में प्रवेश ले सकते हैं।"),
         ("badge", "अप्रेंटिसशिप सहायता", "अगस्त 2016 में हमारे 100% सीविंग टेक्नोलॉजी पास-आउट छात्रों के अप्रेंटिसशिप फॉर्म भरवाए गए।"), SCH_HI],
    faq=[("कानपुर में सीविंग टेक्नोलॉजी के लिए सबसे अच्छा आईटीआई कौन सा है?", "ऐसा मान्यता प्राप्त आईटीआई चुनें जिसमें चालू सीविंग लैब, अनुभवी इंस्ट्रक्टर और अप्रेंटिसशिप सहायता हो। शुभ स्नेह प्राइवेट आईटीआई, गोविंद नगर में 8वीं पास छात्रों के लिए 1 साल का सीविंग टेक्नोलॉजी ट्रेड, सिलाई मशीनों पर प्रैक्टिकल ट्रेनिंग, अप्रेंटिसशिप सहायता और छात्रवृत्ति मदद उपलब्ध है।"),
         ("आईटीआई सीविंग टेक्नोलॉजी कोर्स कितने साल का है?", "1 साल। इसमें 3 मॉड्यूल हैं: बेसिक ऑपरेशन, गारमेंट कंस्ट्रक्शन और स्पेशल टेक्निक।"),
         ("आईटीआई सीविंग टेक्नोलॉजी के लिए कौन आवेदन कर सकता है?", "किसी भी मान्यता प्राप्त बोर्ड से 8वीं पास छात्र।"),
         ("सीविंग टेक्नोलॉजी के बाद कौन सी नौकरी मिलती है?", "टेलर या ड्रेसमेकर, सीविंग रूम असिस्टेंट, पैटर्न कटर, ड्रेस डिज़ाइनर, फैब्रिक मशीन ऑपरेटर, टेक्नीशियन, ट्रेनर या शिक्षक, और अनुभव के बाद सुपरवाइज़र।"),
         ("सीविंग टेक्नोलॉजी के बाद सैलरी कितनी मिलती है?", f"शुरुआत में आमतौर पर {RS}12,000&ndash;16,000 प्रति माह। अप्रेंटिसशिप में {RS}9,000&ndash;12,000 प्रति माह स्टाइपेंड, और सरकारी विभागों व बड़ी कंपनियों में आमतौर पर {RS}14,000&ndash;18,000 प्रति माह से शुरुआत।"),
         GIRLS_HI, HOW_HI]),
}

HI_COURSE = {"fitter-hindi.html": ("P2Y", "10वीं पास (विज्ञान)", "नेशनल ट्रेड सर्टिफिकेट (NCVT)"),
             "electrician-hindi.html": ("P2Y", "10वीं पास (विज्ञान)", "नेशनल ट्रेड सर्टिफिकेट (NCVT)"),
             "sewing-hindi.html": ("P1Y", "8वीं पास", "आईटीआई ट्रेड सर्टिफिकेट")}
HI_OTHERS = {"fitter-hindi.html": ("फिटर", "2 वर्ष, 10वीं पास", "wrench"), "electrician-hindi.html": ("इलेक्ट्रीशियन", "2 वर्ष, 10वीं पास", "bolt"),
             "sewing-hindi.html": ("सीविंग टेक्नोलॉजी", "1 वर्ष, 8वीं पास", "scissors")}


def hindi_trade(rel_path, t):
    enq = f"{FORM}?trade={rel_path.split('-')[0]}"  # tick this trade on the enquiry form
    others = [(h, a, b, i) for h, (a, b, i) in HI_OTHERS.items() if h != rel_path]
    badges = [ic("calendar", "w-4 h-4 text-yellow-300") + "एडमिशन 2027-28: जून – 28 अगस्त", ic("badge", "w-4 h-4 text-yellow-300") + ("NCVT मान्यता" if t["icon"] != "scissors" else "आईटीआई वोकेशनल ट्रेड"),
              ic("users", "w-4 h-4 text-yellow-300") + "लड़कियों और लड़कों के लिए"]
    body = (hero(t["word"], [HI_HOME, HI_CRUMB], "ट्रेड", t["h1"], t["lead"], img=t["hero"], badges=badges, overlap=True, floats=t["floats"], lang="hi", form=enq)
            + overlap(fact_cards(t["facts"]))
            + section(img_text(t["slide"][0], t["slide"][1], eyebrow("ट्रेड के बारे में") + f'<h2 class="text-3xl md:text-4xl font-extrabold text-gray-900 mb-6">{t["about_title"]}</h2>' + checks(t["about"]), t["slide"][2], t["slide"][3]))
            + section(heading("सिलेबस", "आप क्या सीखेंगे") + chips(t["learn"], t["icon"]), bg="white")
            + section('<div class="grid lg:grid-cols-2 gap-12">'
                      + '<div>' + heading("कोर्स का सफ़र", "एडमिशन से नौकरी तक", center=False) + steps(t["path"]) + '</div>'
                      + '<div>' + heading("योग्यता", "कौन आवेदन कर सकता है?", center=False) + checks(t["elig"])
                      + '<div class="mt-8">' + note("<strong>एडमिशन 2027-28:</strong> जून 2027 से 28 अगस्त 2027 तक। कार्यालय सोमवार से शनिवार, सुबह 10:00 से शाम 5:30 तक खुला रहता है।", "calendar") + '</div></div></div>')
            + section(heading("करियर", "आईटीआई के बाद नौकरियाँ") + chips(t["jobs"], "briefcase")
                      + '<h3 class="reveal text-2xl font-extrabold text-gray-900 mt-12 mb-5 text-center">सरकारी और बड़े नियोक्ता</h3>' + chips(t["govt"], "building", "red"), bg="white")
            + section(heading("सैलरी", "आईटीआई के बाद कितनी कमाई?", sub="ये सामान्य अनुमान हैं; असली वेतन कंपनी, शहर और अनुभव पर निर्भर करता है।") + salary_cards(t["salary"]))
            + section(heading("फोटो", "हमारी वर्कशॉप और लैब") + photos(t["gallery"]), bg="white")
            + section(heading("क्यों चुनें", "शुभ स्नेह आईटीआई क्यों?") + cards(t["why"], cols="sm:grid-cols-2 lg:grid-cols-4"))
            + section(heading("सवाल-जवाब", "अक्सर पूछे जाने वाले प्रश्न") + faq(t["faq"]), bg="white", narrow=True)
            + cta("आज ही एडमिशन के लिए संपर्क करें", text="हमसे मिलें: 126/28 एस ब्लॉक, गोविंद नगर, कानपुर – 208006 (नंदलाल चौराहे के पास), या कॉल करें 8840315353, 7668045002, 6388880489।", lang="hi", form=enq)
            + related(others + [(t["en"], "English में पढ़ें", "Read this page in English", "chat"), ("hindi.html", "हिंदी होम", "शुभ स्नेह आईटीआई की पूरी जानकारी", "star"),
                                ("iti-ke-baad-kya-kare.html", "आईटीआई के बाद क्या करें?", "करियर गाइड", "trend"), ("contact.html", "संपर्क और पता", "मैप और रास्ता", "pin")], title="और जानकारी"))
    dur, prereq, cred = HI_COURSE[rel_path]
    course = course_schema(rel_path, re.sub(r"<[^>]+>", "", t["h1"]), t["lead"], dur, prereq, cred, t["learn"], lang="hi")
    return page(site, rel_path, [HI_HOME, HI_CRUMB, (t["word"], None)], body, title=t["title"], desc=t["desc"],
                schema=[course, faq_schema(t["faq"])], lang="hi", extra_head=hreflang(t["en"], rel_path))


# ====================================================================== career guide articles
def render_blocks(blocks):
    out = []
    for b in blocks:
        kind = b[0]
        if kind == "h2":
            out.append(f'<h2 class="reveal text-2xl md:text-3xl font-extrabold text-gray-900 mt-12 mb-4">{b[1]}</h2>')
        elif kind == "p":
            out.append(f'<p class="reveal text-lg text-gray-700 leading-relaxed mb-4">{b[1]}</p>')
        elif kind == "list":
            out.append('<div class="reveal mb-6">' + checks(b[1]) + "</div>")
        elif kind == "cards":
            out.append('<div class="my-6">' + cards(b[1], cols="sm:grid-cols-2") + "</div>")
        elif kind == "steps":
            out.append('<div class="my-6">' + steps(b[1]) + "</div>")
        elif kind == "table":
            out.append('<div class="my-6">' + compare_table(b[1], b[2], hl=b[3]) + "</div>")
        elif kind == "note":
            out.append('<div class="my-6">' + note(b[1], b[2] if len(b) > 2 else "bulb") + "</div>")
    return "".join(out)


def article_schema(rel_path, headline, desc, lang):
    org = {"@type": "Organization", "name": "Subh Sneh Private ITI", "url": "https://subhsnehiti.com/",
           "logo": {"@type": "ImageObject", "url": "https://subhsnehiti.com/image/icon-192.png"}}
    return {"@context": "https://schema.org", "@type": "Article", "headline": headline, "description": desc, "inLanguage": lang,
            "datePublished": TODAY, "dateModified": TODAY, "author": org, "publisher": org,
            "image": "https://subhsnehiti.com/image/og-image.jpg", "mainEntityOfPage": f"https://subhsnehiti.com/{rel_path}"}


ARTICLES = []  # (rel, lang, other_lang_rel, icon, short title, subtitle, title, desc, h1, lead, blocks, faq)

ARTICLES.append(("what-to-do-after-iti.html", "en", "iti-ke-baad-kya-kare.html", "trend", "What to do after ITI", "Jobs, apprenticeship, polytechnic and more",
    "What to Do After ITI: 6 Career Options | Subh Sneh ITI Kanpur",
    "What to do after ITI Fitter, Electrician or Sewing Technology: apprenticeship, private and government jobs, polytechnic lateral entry, CITS and self-employment.",
    'What to do <span class="text-gradient">after ITI?</span> 6 career options',
    "Finishing ITI opens several paths. Here are the main options for Fitter, Electrician and Sewing Technology pass-outs, and how to choose the right one for you.",
    [("p", "An ITI certificate from NCVT or SCVT is a recognised qualification across India. What you do next depends on whether you want to start earning quickly, aim for a government job, study further or start your own work."),
     ("h2", "The 6 main options"),
     ("cards", [("badge", "1. Apprenticeship", 'Paid on-the-job training with a company, usually for about a year. You earn a monthly stipend and receive a National Apprenticeship Certificate. <a href="iti-apprenticeship-guide.html" class="text-blue-700 font-bold underline">Apprenticeship guide</a>'),
                ("briefcase", "2. Private job", "Factories, workshops, service centres and contractors hire ITI Fitters and Electricians as technicians, machine operators and wiremen, and garment units hire Sewing Technology pass-outs."),
                ("building", "3. Government job", 'Indian Railways, public-sector companies, electricity departments and defence units recruit ITI holders through written exams. <a href="government-jobs-after-iti.html" class="text-blue-700 font-bold underline">Government jobs after ITI</a>'),
                ("cap", "4. Polytechnic diploma", 'In Uttar Pradesh, ITI pass-outs can apply through JEECUP lateral entry for admission to the second year of a polytechnic diploma. <a href="iti-vs-polytechnic.html" class="text-blue-700 font-bold underline">ITI vs polytechnic</a>'),
                ("users", "5. Become an ITI instructor", "The Craft Instructor Training Scheme (CITS) trains ITI pass-outs to teach in ITIs."),
                ("star", "6. Self-employment", "Electricians can take wiring and repair work, Fitters can do fabrication and maintenance, and Sewing Technology pass-outs can start tailoring work. Loans under the PM Mudra Yojana can help with starting capital.")]),
     ("h2", "How to choose"),
     ("table", ["If you want to...", "Consider"], [("Start earning soon", "An apprenticeship or a private job"), ("Get a government job", "An apprenticeship, then prepare for Railway and public-sector exams"),
                                                  ("Study further", "Polytechnic through lateral entry"), ("Teach", "CITS"), ("Be your own boss", "Self-employment, after some work experience")], 1),
     ("note", "Not sure? Many trainees do an apprenticeship first: it pays a stipend, gives real factory experience and keeps every other option open.", "bulb"),
     ("h2", "How Subh Sneh ITI helps"),
     ("p", 'Our placement cell organises campus interviews and job fairs, and helps trainees apply for apprenticeships. More than 25 companies came to our Rojgar Mela 2025 and more than 20 to the Mega Job Fair 2026. See <a href="ins_placement.html" class="text-blue-700 font-bold underline">campus placement</a>.')],
    [("What is the best option after ITI?", "It depends on your goal. An apprenticeship is a good first step for most trainees: you earn a stipend, gain experience and get a National Apprenticeship Certificate. If you want to study further, polytechnic lateral entry is an option."),
     ("Can I do polytechnic after ITI?", "Yes. In Uttar Pradesh, ITI pass-outs can apply through JEECUP lateral entry for admission to the second year of a polytechnic diploma. Check the current JEECUP brochure for eligibility."),
     ("Can I get a government job after ITI?", "Yes. Indian Railways (for example Assistant Loco Pilot and Technician posts), public-sector companies, electricity departments and defence units recruit ITI holders through exams. Always check the official notification for eligibility."),
     ("Can I start my own business after ITI?", "Yes. Many Electricians, Fitters and tailors work for themselves after gaining some experience. Loans under the PM Mudra Yojana can help with starting capital.")]))

ARTICLES.append(("iti-apprenticeship-guide.html", "en", "iti-apprenticeship-hindi.html", "badge", "Apprenticeship after ITI", "Stipend, how to apply, documents",
    "Apprenticeship After ITI: Stipend, How to Apply | Subh Sneh ITI",
    "ITI apprenticeship guide: the government minimum stipend (revised Sept 2025), how to apply on apprenticeshipindia.gov.in and the documents you need.",
    'Apprenticeship after ITI: <span class="text-gradient">stipend and how to apply</span>',
    "An apprenticeship is paid, on-the-job training at a company. For many ITI pass-outs it is the best first step towards a permanent job.",
    [("h2", "What is an apprenticeship?"),
     ("p", "An apprenticeship is training at a real workplace under the Apprentices Act, 1961. You work alongside experienced staff, learn the job and receive a monthly stipend. For ITI pass-outs it usually lasts about a year, depending on the trade and the company."),
     ("h2", "Why do an apprenticeship?"),
     ("list", ["You earn a monthly stipend while you learn.", "You gain real factory or site experience that employers look for.",
               "After the final assessment you receive a National Apprenticeship Certificate.", "Many companies hire good apprentices as permanent staff."]),
     ("h2", "How much is the stipend?"),
     ("p", f'The government sets a minimum monthly stipend. It was revised in September 2025 to a range of {RS}6,800 to {RS}12,300 a month, depending on your qualification, with an increase of 10% in the second year. Companies can pay more than the minimum. Check the current rate for ITI pass-outs on the <a href="{APPRENTICE}" target="_blank" rel="noopener" class="text-blue-700 font-bold underline">apprenticeship portal</a>.'),
     ("h2", "How to apply"),
     ("steps", [("Register on the apprenticeship portal", f'Create a candidate account on <a href="{APPRENTICE}" target="_blank" rel="noopener" class="text-blue-700 font-bold underline">apprenticeshipindia.gov.in</a> with your mobile number, email and Aadhaar.'),
                ("Complete your profile", "Add your education and ITI trade details and upload your documents."),
                ("Search and apply", "Search for openings by trade and location (for example Kanpur) and apply to the companies you like."),
                ("Selection", "The company may call you for a test or interview. Once selected, your apprenticeship contract is registered on the portal."),
                ("Complete the training", "Finish the training period and the final assessment to receive your National Apprenticeship Certificate.")]),
     ("h2", "Documents you need"),
     ("list", ["Aadhaar card", "Class 10 marksheet", "ITI marksheet or certificate", "Bank account details", "Passport-size photo"]),
     ("note", "Our placement cell helps trainees find apprenticeship openings and fill in the forms. Ask at the office or call 8840315353.", "users")],
    [("Is an apprenticeship compulsory after ITI?", "No. It is optional, but it is a good first step: you earn a stipend, gain experience and get a National Apprenticeship Certificate."),
     ("How much stipend do ITI apprentices get?", f"The government minimum was revised in September 2025 to between {RS}6,800 and {RS}12,300 a month depending on qualification, and companies can pay more. Check the current rate for ITI pass-outs on apprenticeshipindia.gov.in."),
     ("Where do I apply for an apprenticeship?", "On the government apprenticeship portal, apprenticeshipindia.gov.in. Some companies also announce apprenticeships on their own websites."),
     ("How long is an apprenticeship after ITI?", "Usually about a year for ITI pass-outs, but it depends on the trade and the company.")]))

ARTICLES.append(("iti-vs-polytechnic.html", "en", "iti-ya-polytechnic.html", "cap", "ITI vs polytechnic", "Which is better for you?",
    "ITI vs Polytechnic After Class 10: Which Is Better? | Subh Sneh",
    "ITI or polytechnic after class 10? Compare duration, eligibility, UP admission, certificates and jobs, and how ITI pass-outs join polytechnic in year 2.",
    'ITI vs polytechnic: <span class="text-gradient">which is better for you?</span>',
    "Both are good technical paths after school. ITI is shorter and focused on hands-on trade skills; a polytechnic diploma is longer and covers more engineering theory.",
    [("h2", "ITI and polytechnic compared"),
     ("table", ["", "ITI", "Polytechnic diploma"],
      [("Eligibility", "Class 8 or class 10, depending on the trade", "Class 10 for the first year"),
       ("Duration", "1 or 2 years", "3 years (2 years with lateral entry)"),
       ("Focus", "Hands-on trade skills", "Engineering theory and practicals"),
       ("Certificate", "National or State Trade Certificate (NCVT/SCVT)", "Diploma from the state technical board"),
       ("Admission in UP", "UP SCVT online merit on class 10 marks, or management seats", "JEECUP entrance exam"),
       ("Typical jobs", "Fitter, electrician, technician, operator", "Junior engineer and supervisor roles"),
       ("Start earning", "Sooner", "Later")], 1),
     ("h2", "You can do both"),
     ("p", "You do not have to choose forever. In Uttar Pradesh, ITI pass-outs can apply through JEECUP lateral entry for admission to the second year of a polytechnic diploma. Eligibility rules can change each year, so check the current JEECUP brochure."),
     ("h2", "Which should you choose?"),
     ("list", ["Choose ITI if you enjoy practical work and want to start earning sooner.", "Choose polytechnic if you want deeper engineering knowledge and junior engineer roles.",
               "Choose ITI first if you want a job sooner and the option of a diploma later through lateral entry."]),
     ("note", 'Interested in ITI? See our <a href="fitter.html" class="text-blue-700 font-bold underline">Fitter</a>, <a href="electrician.html" class="text-blue-700 font-bold underline">Electrician</a> and <a href="sewing.html" class="text-blue-700 font-bold underline">Sewing Technology</a> trades. Admission 2027-28 runs from June 2027 to 28 August 2027.', "bulb")],
    [("Which is better, ITI or polytechnic?", "Neither is better for everyone. ITI is shorter and practical, so you start earning sooner. A polytechnic diploma takes longer and leads to junior engineer roles. You can also do ITI first and join polytechnic later through lateral entry."),
     ("Can I join polytechnic after ITI?", "Yes. In Uttar Pradesh, ITI pass-outs can apply through JEECUP lateral entry for admission to the second year of a polytechnic diploma. Check the current JEECUP brochure for eligibility."),
     ("Is an ITI certificate valid for government jobs?", "Yes. Many government jobs, such as Railway Assistant Loco Pilot and Technician posts, accept class 10 plus an ITI certificate in listed trades."),
     ("How long is ITI compared with polytechnic?", "ITI takes 1 or 2 years depending on the trade; a polytechnic diploma takes 3 years, or 2 years with lateral entry.")]))

ARTICLES.append(("government-jobs-after-iti.html", "en", "iti-ke-baad-sarkari-naukri.html", "building", "Government jobs after ITI", "Railways, PSUs, electricity, defence",
    "Government Jobs After ITI Fitter & Electrician | Subh Sneh ITI",
    "Government jobs after ITI Fitter and Electrician: Railway ALP and Technician, PSUs, electricity departments, defence and ITI instructor, and how to prepare.",
    'Government jobs after <span class="text-gradient">ITI Fitter and Electrician</span>',
    "An ITI certificate from NCVT or SCVT is an accepted qualification for many government jobs. Here are the main ones, and how to prepare.",
    [("h2", "Where ITI holders can apply"),
     ("cards", [("train", "Indian Railways", "Assistant Loco Pilot and Technician posts are open to class 10 plus ITI holders in listed trades, which include Fitter and Electrician. Selection is through computer-based tests."),
                ("building", "Public-sector companies", "Companies such as BHEL, NTPC, SAIL, GAIL and Indian Oil recruit ITI technicians and take ITI apprentices."),
                ("bolt", "Electricity departments", "State power corporations recruit ITI Electricians for technician posts."),
                ("shield", "Defence", "Defence establishments recruit tradesmen, and Kanpur has several defence factories that take ITI apprentices from time to time."),
                ("users", "ITI instructor", "After the Craft Instructor Training Scheme (CITS) you can teach in government and private ITIs."),
                ("badge", "Apprenticeship first", "An apprenticeship in a government or public-sector unit is a common route, and some posts accept the National Apprenticeship Certificate.")]),
     ("h2", "How to prepare"),
     ("steps", [("Pass ITI with good marks", "Your trade knowledge is tested in most exams."), ("Consider an apprenticeship", "It adds experience and a National Apprenticeship Certificate."),
                ("Follow official notifications", "Railway Recruitment Board, company and state websites announce vacancies, eligibility and age limits."),
                ("Prepare for the written test", "Most tests cover maths, reasoning, general science, general awareness and trade theory.")]),
     ("note", "Eligibility, age limits and vacancies change with every recruitment. Always read the official notification before you apply.", "bulb")],
    [("Which government jobs can I get after ITI Fitter?", "Railway Assistant Loco Pilot and Technician posts, technician posts in public-sector companies such as BHEL, NTPC and SAIL, defence tradesman posts and apprenticeships, and ITI instructor posts after CITS."),
     ("Which government jobs can I get after ITI Electrician?", "Railway Assistant Loco Pilot and Technician posts, technician posts in state electricity departments and public-sector companies, defence tradesman posts, and ITI instructor posts after CITS."),
     ("Is a private ITI certificate valid for government jobs?", "Yes. The certificate is issued by NCVT or SCVT, not by the institute, so it is treated the same as a government ITI certificate for the same trade."),
     ("How do I find government job notifications?", "Follow the official Railway Recruitment Board, company and state government websites. Our placement cell also shares opportunities with trainees.")]))

# ---------------------------------------------------------------- Hindi articles
ARTICLES.append(("iti-ke-baad-kya-kare.html", "hi", "what-to-do-after-iti.html", "trend", "आईटीआई के बाद क्या करें?", "नौकरी, अप्रेंटिसशिप, पॉलिटेक्निक",
    "आईटीआई के बाद क्या करें? 6 करियर विकल्प | शुभ स्नेह आईटीआई",
    "आईटीआई फिटर, इलेक्ट्रीशियन या सीविंग टेक्नोलॉजी के बाद क्या करें: अप्रेंटिसशिप, प्राइवेट और सरकारी नौकरी, पॉलिटेक्निक लेटरल एंट्री, CITS और स्वरोज़गार।",
    'आईटीआई के बाद <span class="text-gradient">क्या करें?</span> 6 करियर विकल्प',
    "आईटीआई पूरा करने के बाद कई रास्ते खुलते हैं। फिटर, इलेक्ट्रीशियन और सीविंग टेक्नोलॉजी पास छात्रों के लिए मुख्य विकल्प और सही विकल्प चुनने का तरीका यहाँ है।",
    [("p", "NCVT या SCVT का आईटीआई सर्टिफिकेट पूरे भारत में मान्य योग्यता है। आगे क्या करें, यह इस पर निर्भर करता है कि आप जल्दी कमाना चाहते हैं, सरकारी नौकरी चाहते हैं, आगे पढ़ना चाहते हैं या अपना काम शुरू करना चाहते हैं।"),
     ("h2", "6 मुख्य विकल्प"),
     ("cards", [("badge", "1. अप्रेंटिसशिप", 'किसी कंपनी में वेतन (स्टाइपेंड) के साथ काम पर ट्रेनिंग, आमतौर पर लगभग एक साल। ट्रेनिंग के बाद नेशनल अप्रेंटिसशिप सर्टिफिकेट मिलता है। <a href="iti-apprenticeship-hindi.html" class="text-blue-700 font-bold underline">अप्रेंटिसशिप गाइड</a>'),
                ("briefcase", "2. प्राइवेट नौकरी", "फैक्ट्रियाँ, वर्कशॉप, सर्विस सेंटर और ठेकेदार आईटीआई फिटर और इलेक्ट्रीशियन को टेक्नीशियन, मशीन ऑपरेटर और वायरमैन के रूप में रखते हैं; गारमेंट यूनिट सीविंग टेक्नोलॉजी पास छात्रों को रखती हैं।"),
                ("building", "3. सरकारी नौकरी", 'भारतीय रेलवे, सरकारी कंपनियाँ (PSU), बिजली विभाग और रक्षा इकाइयाँ लिखित परीक्षा से आईटीआई पास छात्रों की भर्ती करती हैं। <a href="iti-ke-baad-sarkari-naukri.html" class="text-blue-700 font-bold underline">आईटीआई के बाद सरकारी नौकरी</a>'),
                ("cap", "4. पॉलिटेक्निक डिप्लोमा", 'उत्तर प्रदेश में आईटीआई पास छात्र JEECUP लेटरल एंट्री से पॉलिटेक्निक डिप्लोमा के दूसरे वर्ष में प्रवेश के लिए आवेदन कर सकते हैं। <a href="iti-ya-polytechnic.html" class="text-blue-700 font-bold underline">आईटीआई या पॉलिटेक्निक</a>'),
                ("users", "5. आईटीआई इंस्ट्रक्टर बनें", "क्राफ्ट इंस्ट्रक्टर ट्रेनिंग स्कीम (CITS) से आईटीआई पास छात्र आईटीआई में पढ़ाने के लिए तैयार होते हैं।"),
                ("star", "6. स्वरोज़गार", "इलेक्ट्रीशियन वायरिंग और रिपेयर का काम, फिटर फैब्रिकेशन और मेंटेनेंस, और सीविंग टेक्नोलॉजी पास छात्र सिलाई का काम शुरू कर सकते हैं। प्रधानमंत्री मुद्रा योजना के लोन से शुरुआती पूँजी में मदद मिल सकती है।")]),
     ("h2", "सही विकल्प कैसे चुनें"),
     ("table", ["अगर आप चाहते हैं...", "विचार करें"], [("जल्दी कमाई शुरू करना", "अप्रेंटिसशिप या प्राइवेट नौकरी"), ("सरकारी नौकरी", "अप्रेंटिसशिप, फिर रेलवे और PSU परीक्षाओं की तैयारी"),
                                                 ("आगे पढ़ाई", "लेटरल एंट्री से पॉलिटेक्निक"), ("पढ़ाना", "CITS"), ("अपना काम", "कुछ अनुभव के बाद स्वरोज़गार")], 1),
     ("note", "तय नहीं कर पा रहे? कई छात्र पहले अप्रेंटिसशिप करते हैं: इसमें स्टाइपेंड मिलता है, फैक्ट्री का असली अनुभव मिलता है और बाकी सभी विकल्प खुले रहते हैं।", "bulb"),
     ("h2", "शुभ स्नेह आईटीआई कैसे मदद करता है"),
     ("p", 'हमारा प्लेसमेंट सेल कैंपस इंटरव्यू और जॉब फेयर आयोजित करता है और अप्रेंटिसशिप के आवेदन में मदद करता है। रोजगार मेला 2025 में 25 से अधिक और मेगा जॉब फेयर 2026 में 20 से अधिक कंपनियाँ आईं। <a href="hindi.html" class="text-blue-700 font-bold underline">शुभ स्नेह आईटीआई के बारे में</a>।')],
    [("आईटीआई के बाद सबसे अच्छा विकल्प क्या है?", "यह आपके लक्ष्य पर निर्भर करता है। ज़्यादातर छात्रों के लिए अप्रेंटिसशिप अच्छी शुरुआत है: स्टाइपेंड, अनुभव और नेशनल अप्रेंटिसशिप सर्टिफिकेट मिलता है। आगे पढ़ना हो तो पॉलिटेक्निक लेटरल एंट्री एक विकल्प है।"),
     ("क्या आईटीआई के बाद पॉलिटेक्निक कर सकते हैं?", "हाँ। उत्तर प्रदेश में आईटीआई पास छात्र JEECUP लेटरल एंट्री से पॉलिटेक्निक डिप्लोमा के दूसरे वर्ष में प्रवेश के लिए आवेदन कर सकते हैं। योग्यता के लिए हर साल का JEECUP ब्रोशर देखें।"),
     ("क्या आईटीआई के बाद सरकारी नौकरी मिल सकती है?", "हाँ। भारतीय रेलवे (जैसे असिस्टेंट लोको पायलट और टेक्नीशियन), सरकारी कंपनियाँ, बिजली विभाग और रक्षा इकाइयाँ परीक्षा से आईटीआई पास छात्रों की भर्ती करती हैं। योग्यता के लिए हमेशा आधिकारिक अधिसूचना देखें।"),
     ("क्या आईटीआई के बाद अपना काम शुरू कर सकते हैं?", "हाँ। कई इलेक्ट्रीशियन, फिटर और टेलर कुछ अनुभव के बाद अपना काम करते हैं। प्रधानमंत्री मुद्रा योजना के लोन से शुरुआती पूँजी में मदद मिल सकती है।")]))

ARTICLES.append(("iti-apprenticeship-hindi.html", "hi", "iti-apprenticeship-guide.html", "badge", "आईटीआई के बाद अप्रेंटिसशिप", "स्टाइपेंड, आवेदन, दस्तावेज़",
    "आईटीआई के बाद अप्रेंटिसशिप: स्टाइपेंड और आवेदन | शुभ स्नेह आईटीआई",
    "आईटीआई अप्रेंटिसशिप गाइड: अप्रेंटिसशिप क्या है, सरकार का न्यूनतम स्टाइपेंड (सितंबर 2025 में संशोधित), apprenticeshipindia.gov.in पर आवेदन कैसे करें और ज़रूरी दस्तावेज़।",
    'आईटीआई के बाद अप्रेंटिसशिप: <span class="text-gradient">स्टाइपेंड और आवेदन</span>',
    "अप्रेंटिसशिप किसी कंपनी में वेतन (स्टाइपेंड) के साथ काम पर मिलने वाली ट्रेनिंग है। कई आईटीआई पास छात्रों के लिए यह पक्की नौकरी की ओर सबसे अच्छा पहला कदम है।",
    [("h2", "अप्रेंटिसशिप क्या है?"),
     ("p", "अप्रेंटिसशिप, अप्रेंटिसेज़ एक्ट 1961 के तहत असली कार्यस्थल पर ट्रेनिंग है। आप अनुभवी लोगों के साथ काम करते हुए काम सीखते हैं और हर महीने स्टाइपेंड पाते हैं। आईटीआई पास छात्रों के लिए यह आमतौर पर लगभग एक साल की होती है, जो ट्रेड और कंपनी पर निर्भर करती है।"),
     ("h2", "अप्रेंटिसशिप क्यों करें?"),
     ("list", ["सीखते हुए हर महीने स्टाइपेंड मिलता है।", "फैक्ट्री या साइट का असली अनुभव मिलता है, जो कंपनियाँ चाहती हैं।",
               "अंतिम मूल्यांकन के बाद नेशनल अप्रेंटिसशिप सर्टिफिकेट मिलता है।", "कई कंपनियाँ अच्छे अप्रेंटिस को पक्की नौकरी देती हैं।"]),
     ("h2", "स्टाइपेंड कितना मिलता है?"),
     ("p", f'सरकार न्यूनतम मासिक स्टाइपेंड तय करती है। सितंबर 2025 में इसे योग्यता के अनुसार {RS}6,800 से {RS}12,300 प्रति माह किया गया, और दूसरे वर्ष में 10% बढ़ोतरी होती है। कंपनियाँ न्यूनतम से ज़्यादा भी दे सकती हैं। आईटीआई पास छात्रों की मौजूदा दर <a href="{APPRENTICE}" target="_blank" rel="noopener" class="text-blue-700 font-bold underline">अप्रेंटिसशिप पोर्टल</a> पर देखें।'),
     ("h2", "आवेदन कैसे करें"),
     ("steps", [("अप्रेंटिसशिप पोर्टल पर रजिस्ट्रेशन करें", f'<a href="{APPRENTICE}" target="_blank" rel="noopener" class="text-blue-700 font-bold underline">apprenticeshipindia.gov.in</a> पर मोबाइल नंबर, ईमेल और आधार से उम्मीदवार खाता बनाएँ।'),
                ("प्रोफ़ाइल पूरी करें", "अपनी पढ़ाई और आईटीआई ट्रेड की जानकारी भरें और दस्तावेज़ अपलोड करें।"),
                ("खोजें और आवेदन करें", "ट्रेड और जगह (जैसे कानपुर) के अनुसार अवसर खोजें और पसंद की कंपनियों में आवेदन करें।"),
                ("चयन", "कंपनी टेस्ट या इंटरव्यू के लिए बुला सकती है। चयन के बाद आपका अप्रेंटिसशिप अनुबंध पोर्टल पर दर्ज होता है।"),
                ("ट्रेनिंग पूरी करें", "ट्रेनिंग और अंतिम मूल्यांकन पूरा करने पर नेशनल अप्रेंटिसशिप सर्टिफिकेट मिलता है।")]),
     ("h2", "ज़रूरी दस्तावेज़"),
     ("list", ["आधार कार्ड", "10वीं की मार्कशीट", "आईटीआई की मार्कशीट या सर्टिफिकेट", "बैंक खाते की जानकारी", "पासपोर्ट साइज़ फोटो"]),
     ("note", "हमारा प्लेसमेंट सेल अप्रेंटिसशिप के अवसर खोजने और फॉर्म भरने में मदद करता है। कार्यालय में पूछें या 8840315353 पर कॉल करें।", "users")],
    [("क्या आईटीआई के बाद अप्रेंटिसशिप ज़रूरी है?", "नहीं, यह वैकल्पिक है, लेकिन अच्छी शुरुआत है: स्टाइपेंड, अनुभव और नेशनल अप्रेंटिसशिप सर्टिफिकेट मिलता है।"),
     ("आईटीआई अप्रेंटिस को कितना स्टाइपेंड मिलता है?", f"सितंबर 2025 में सरकार ने न्यूनतम स्टाइपेंड योग्यता के अनुसार {RS}6,800 से {RS}12,300 प्रति माह किया; कंपनियाँ ज़्यादा भी दे सकती हैं। आईटीआई पास छात्रों की मौजूदा दर apprenticeshipindia.gov.in पर देखें।"),
     ("अप्रेंटिसशिप के लिए आवेदन कहाँ करें?", "सरकारी अप्रेंटिसशिप पोर्टल apprenticeshipindia.gov.in पर। कुछ कंपनियाँ अपनी वेबसाइट पर भी अप्रेंटिसशिप की सूचना देती हैं।"),
     ("आईटीआई के बाद अप्रेंटिसशिप कितने समय की होती है?", "आईटीआई पास छात्रों के लिए आमतौर पर लगभग एक साल, लेकिन यह ट्रेड और कंपनी पर निर्भर करता है।")]))

ARTICLES.append(("iti-ya-polytechnic.html", "hi", "iti-vs-polytechnic.html", "cap", "आईटीआई या पॉलिटेक्निक?", "आपके लिए कौन बेहतर",
    "आईटीआई या पॉलिटेक्निक: 10वीं के बाद कौन बेहतर? | शुभ स्नेह आईटीआई",
    "10वीं के बाद आईटीआई या पॉलिटेक्निक? अवधि, योग्यता, यूपी में एडमिशन, सर्टिफिकेट और नौकरियों की तुलना, और आईटीआई के बाद पॉलिटेक्निक के दूसरे वर्ष में प्रवेश।",
    'आईटीआई या पॉलिटेक्निक: <span class="text-gradient">आपके लिए कौन बेहतर?</span>',
    "स्कूल के बाद दोनों अच्छे तकनीकी रास्ते हैं। आईटीआई छोटा और हाथ के काम पर केंद्रित है; पॉलिटेक्निक डिप्लोमा लंबा है और इसमें इंजीनियरिंग थ्योरी ज़्यादा होती है।",
    [("h2", "आईटीआई और पॉलिटेक्निक की तुलना"),
     ("table", ["", "आईटीआई", "पॉलिटेक्निक डिप्लोमा"],
      [("योग्यता", "ट्रेड के अनुसार 8वीं या 10वीं पास", "पहले वर्ष के लिए 10वीं पास"),
       ("अवधि", "1 या 2 वर्ष", "3 वर्ष (लेटरल एंट्री से 2 वर्ष)"),
       ("फोकस", "हाथ का काम, ट्रेड स्किल", "इंजीनियरिंग थ्योरी और प्रैक्टिकल"),
       ("सर्टिफिकेट", "नेशनल या स्टेट ट्रेड सर्टिफिकेट (NCVT/SCVT)", "राज्य तकनीकी शिक्षा बोर्ड का डिप्लोमा"),
       ("यूपी में एडमिशन", "10वीं के अंकों पर UP SCVT ऑनलाइन मेरिट, या मैनेजमेंट सीट", "JEECUP प्रवेश परीक्षा"),
       ("आम नौकरियाँ", "फिटर, इलेक्ट्रीशियन, टेक्नीशियन, ऑपरेटर", "जूनियर इंजीनियर और सुपरवाइज़र"),
       ("कमाई शुरू", "जल्दी", "बाद में")], 1),
     ("h2", "आप दोनों कर सकते हैं"),
     ("p", "आपको हमेशा के लिए एक ही चुनना ज़रूरी नहीं। उत्तर प्रदेश में आईटीआई पास छात्र JEECUP लेटरल एंट्री से पॉलिटेक्निक डिप्लोमा के दूसरे वर्ष में प्रवेश के लिए आवेदन कर सकते हैं। नियम हर साल बदल सकते हैं, इसलिए मौजूदा JEECUP ब्रोशर ज़रूर देखें।"),
     ("h2", "आपको क्या चुनना चाहिए?"),
     ("list", ["अगर आपको प्रैक्टिकल काम पसंद है और जल्दी कमाना चाहते हैं तो आईटीआई चुनें।", "अगर इंजीनियरिंग की गहरी जानकारी और जूनियर इंजीनियर की नौकरी चाहते हैं तो पॉलिटेक्निक चुनें।",
               "जल्दी नौकरी और बाद में लेटरल एंट्री से डिप्लोमा का विकल्प चाहते हैं तो पहले आईटीआई करें।"]),
     ("note", 'आईटीआई में रुचि है? हमारे <a href="fitter-hindi.html" class="text-blue-700 font-bold underline">फिटर</a>, <a href="electrician-hindi.html" class="text-blue-700 font-bold underline">इलेक्ट्रीशियन</a> और <a href="sewing-hindi.html" class="text-blue-700 font-bold underline">सीविंग टेक्नोलॉजी</a> ट्रेड देखें। एडमिशन 2027-28: जून 2027 से 28 अगस्त 2027 तक।', "bulb")],
    [("आईटीआई और पॉलिटेक्निक में कौन बेहतर है?", "सबके लिए एक जवाब नहीं है। आईटीआई छोटा और प्रैक्टिकल है, इसलिए कमाई जल्दी शुरू होती है। पॉलिटेक्निक डिप्लोमा में ज़्यादा समय लगता है और जूनियर इंजीनियर की नौकरियाँ मिलती हैं। आप पहले आईटीआई करके बाद में लेटरल एंट्री से पॉलिटेक्निक भी कर सकते हैं।"),
     ("क्या आईटीआई के बाद पॉलिटेक्निक में प्रवेश मिल सकता है?", "हाँ। उत्तर प्रदेश में आईटीआई पास छात्र JEECUP लेटरल एंट्री से पॉलिटेक्निक डिप्लोमा के दूसरे वर्ष में प्रवेश के लिए आवेदन कर सकते हैं। योग्यता के लिए मौजूदा JEECUP ब्रोशर देखें।"),
     ("क्या आईटीआई सर्टिफिकेट सरकारी नौकरी के लिए मान्य है?", "हाँ। कई सरकारी नौकरियाँ, जैसे रेलवे असिस्टेंट लोको पायलट और टेक्नीशियन, सूचीबद्ध ट्रेड में 10वीं और आईटीआई सर्टिफिकेट स्वीकार करती हैं।"),
     ("आईटीआई और पॉलिटेक्निक कितने साल के होते हैं?", "आईटीआई ट्रेड के अनुसार 1 या 2 साल का; पॉलिटेक्निक डिप्लोमा 3 साल का, या लेटरल एंट्री से 2 साल का।")]))

ARTICLES.append(("iti-ke-baad-sarkari-naukri.html", "hi", "government-jobs-after-iti.html", "building", "आईटीआई के बाद सरकारी नौकरी", "रेलवे, PSU, बिजली विभाग, रक्षा",
    "आईटीआई फिटर और इलेक्ट्रीशियन के बाद सरकारी नौकरी | शुभ स्नेह आईटीआई",
    "आईटीआई फिटर और इलेक्ट्रीशियन के बाद सरकारी नौकरियाँ: रेलवे ALP और टेक्नीशियन, सरकारी कंपनियाँ, बिजली विभाग, रक्षा और आईटीआई इंस्ट्रक्टर, और तैयारी कैसे करें।",
    'आईटीआई फिटर और इलेक्ट्रीशियन के बाद <span class="text-gradient">सरकारी नौकरी</span>',
    "NCVT या SCVT का आईटीआई सर्टिफिकेट कई सरकारी नौकरियों के लिए मान्य योग्यता है। मुख्य नौकरियाँ और तैयारी का तरीका यहाँ है।",
    [("h2", "आईटीआई पास कहाँ आवेदन कर सकते हैं"),
     ("cards", [("train", "भारतीय रेलवे", "असिस्टेंट लोको पायलट और टेक्नीशियन पदों के लिए सूचीबद्ध ट्रेड में 10वीं और आईटीआई चाहिए; इनमें फिटर और इलेक्ट्रीशियन शामिल हैं। चयन कंप्यूटर आधारित परीक्षा से होता है।"),
                ("building", "सरकारी कंपनियाँ (PSU)", "BHEL, NTPC, SAIL, GAIL और इंडियन ऑयल जैसी कंपनियाँ आईटीआई टेक्नीशियन की भर्ती करती हैं और आईटीआई अप्रेंटिस रखती हैं।"),
                ("bolt", "बिजली विभाग", "राज्य बिजली निगम टेक्नीशियन पदों के लिए आईटीआई इलेक्ट्रीशियन की भर्ती करते हैं।"),
                ("shield", "रक्षा (डिफेंस)", "रक्षा प्रतिष्ठान ट्रेड्समैन की भर्ती करते हैं, और कानपुर में कई रक्षा फैक्ट्रियाँ समय-समय पर आईटीआई अप्रेंटिस रखती हैं।"),
                ("users", "आईटीआई इंस्ट्रक्टर", "क्राफ्ट इंस्ट्रक्टर ट्रेनिंग स्कीम (CITS) के बाद आप सरकारी और प्राइवेट आईटीआई में पढ़ा सकते हैं।"),
                ("badge", "पहले अप्रेंटिसशिप", "सरकारी या PSU इकाई में अप्रेंटिसशिप एक आम रास्ता है, और कुछ पद नेशनल अप्रेंटिसशिप सर्टिफिकेट स्वीकार करते हैं।")]),
     ("h2", "तैयारी कैसे करें"),
     ("steps", [("अच्छे अंकों से आईटीआई पास करें", "ज़्यादातर परीक्षाओं में ट्रेड का ज्ञान परखा जाता है।"), ("अप्रेंटिसशिप पर विचार करें", "इससे अनुभव और नेशनल अप्रेंटिसशिप सर्टिफिकेट मिलता है।"),
                ("आधिकारिक अधिसूचनाएँ देखते रहें", "रेलवे भर्ती बोर्ड, कंपनियों और राज्य की वेबसाइटें रिक्तियाँ, योग्यता और आयु सीमा बताती हैं।"),
                ("लिखित परीक्षा की तैयारी करें", "ज़्यादातर परीक्षाओं में गणित, रीज़निंग, सामान्य विज्ञान, सामान्य ज्ञान और ट्रेड थ्योरी होती है।")]),
     ("note", "योग्यता, आयु सीमा और रिक्तियाँ हर भर्ती में बदलती हैं। आवेदन से पहले हमेशा आधिकारिक अधिसूचना पढ़ें।", "bulb")],
    [("आईटीआई फिटर के बाद कौन सी सरकारी नौकरी मिलती है?", "रेलवे असिस्टेंट लोको पायलट और टेक्नीशियन, BHEL, NTPC और SAIL जैसी सरकारी कंपनियों में टेक्नीशियन, रक्षा में ट्रेड्समैन और अप्रेंटिसशिप, और CITS के बाद आईटीआई इंस्ट्रक्टर।"),
     ("आईटीआई इलेक्ट्रीशियन के बाद कौन सी सरकारी नौकरी मिलती है?", "रेलवे असिस्टेंट लोको पायलट और टेक्नीशियन, राज्य बिजली विभाग और सरकारी कंपनियों में टेक्नीशियन, रक्षा में ट्रेड्समैन, और CITS के बाद आईटीआई इंस्ट्रक्टर।"),
     ("क्या प्राइवेट आईटीआई का सर्टिफिकेट सरकारी नौकरी के लिए मान्य है?", "हाँ। सर्टिफिकेट NCVT या SCVT जारी करती है, संस्थान नहीं, इसलिए उसी ट्रेड में यह सरकारी आईटीआई के सर्टिफिकेट के बराबर है।"),
     ("सरकारी नौकरी की सूचना कहाँ मिलेगी?", "रेलवे भर्ती बोर्ड, कंपनियों और राज्य सरकार की आधिकारिक वेबसाइटें देखें। हमारा प्लेसमेंट सेल भी छात्रों के साथ अवसर साझा करता है।")]))


def article_page(a):
    rel_path, lang, other, icon, short, sub, title, desc, h1, lead, blocks, qa = a
    hi = lang == "hi"
    hub = ("करियर गाइड", "career-guide.html") if hi else ("Career guide", "career-guide.html")
    home = HI_HOME if hi else HOME
    siblings = [(r, s, sb, i) for (r, l, _o, i, s, sb, *_rest) in ARTICLES if l == lang and r != rel_path]
    switch = (other, "English में पढ़ें", "Read this guide in English", "chat") if hi else (other, "हिंदी में पढ़ें", "Read this guide in Hindi", "chat")
    body = (hero_panel(short, [home, hub], "करियर गाइड" if hi else "Career guide", h1, lead, icon,
                       ([sub, "शुभ स्नेह आईटीआई, कानपुर", "अपडेट: नवंबर 2026"] if hi else [sub, "By Subh Sneh ITI, Kanpur", "Updated November 2026"]), lang=lang)
            + section('<article class="max-w-3xl mx-auto">' + render_blocks(blocks) + "</article>", bg="white")
            + section(heading("सवाल-जवाब" if hi else "Questions", "अक्सर पूछे जाने वाले प्रश्न" if hi else "Frequently asked questions") + faq(qa), narrow=True)
            + (cta("आईटीआई एडमिशन के बारे में पूछें", text="126/28 एस ब्लॉक, गोविंद नगर, कानपुर – 208006 (नंदलाल चौराहे के पास), या कॉल करें 8840315353।", lang="hi") if hi
               else cta("Ask us about ITI admission"))
            + related(siblings + [switch], title="और गाइड" if hi else "More guides"))
    crumbs = [home, hub, (short, None)]
    return page(site, rel_path, crumbs, body, title=title, desc=desc, schema=[article_schema(rel_path, re.sub(r"<[^>]+>", "", h1), desc, lang), faq_schema(qa)],
                lang=lang, extra_head=hreflang(other if hi else rel_path, rel_path if hi else other))


def guide_hub():
    def tiles(lang):
        out = []
        for i, (r, l, _o, icon, short, sub, *_rest) in enumerate([a for a in ARTICLES if a[1] == lang]):
            out.append(f"""
        <a href="{r}" class="reveal reveal-d{i % 4} group relative overflow-hidden rounded-2xl bg-white border border-gray-100 shadow-sm p-6 hover:shadow-2xl hover:-translate-y-1 hover:border-blue-200 transition duration-300">
            <span class="w-14 h-14 rounded-2xl bg-gradient-to-br from-blue-600 to-blue-900 text-white flex items-center justify-center mb-4 group-hover:from-red-500 group-hover:to-red-700 group-hover:rotate-6 transition duration-300">{ic(icon)}</span>
            <span class="block text-xl font-extrabold text-gray-900 leading-snug"{' lang="hi"' if lang == "hi" else ""}>{short}</span>
            <span class="block text-gray-600 mt-1"{' lang="hi"' if lang == "hi" else ""}>{sub}</span>
            <span class="inline-flex items-center gap-1 mt-4 font-bold text-blue-800 group-hover:text-red-600">{"पढ़ें" if lang == "hi" else "Read"} {ic("arrow", "w-4 h-4")}</span>
        </a>""")
        return '<div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-5">' + "".join(out) + "</div>"
    body = (hero_panel("Career guide", [HOME], "Career guide", 'ITI <span class="text-gradient">career guide</span>',
                       "Plain answers to the questions students and parents ask us most: what to do after ITI, apprenticeships, polytechnic and government jobs. In English and Hindi.",
                       "trend", ["What to do after ITI", "Apprenticeship and stipend", "ITI vs polytechnic", "Government jobs after ITI"])
            + section(heading("English", "Guides in English") + tiles("en"))
            + section(heading("हिंदी", "हिंदी में गाइड") + tiles("hi"), bg="white")
            + cta("Ask us about ITI admission")
            + rel("adm", "fitter", "elec", "sew", "guide", "govt"))
    return page(site, "career-guide.html", [HOME, ("Career guide", None)], body,
                title="ITI Career Guide: Jobs, Apprenticeship & More | Subh Sneh ITI",
                desc="ITI career guide in English and Hindi: what to do after ITI, apprenticeship stipend, ITI vs polytechnic and government jobs after Fitter and Electrician.")


# ====================================================================== downloads
PROSPECTUS = "downloads/subh-sneh-iti-prospectus-2027-28.pdf"


def downloads_page():
    size = os.path.getsize(os.path.join(ROOT, PROSPECTUS)) // 1024 if os.path.exists(os.path.join(ROOT, PROSPECTUS)) else 0
    pros = f"""
    <div class="reveal grid md:grid-cols-5 gap-0 overflow-hidden rounded-3xl bg-white shadow-2xl">
        <div class="md:col-span-2 relative bg-gradient-to-br from-blue-950 via-blue-900 to-blue-700 text-white p-8 flex flex-col justify-center">
            <div class="absolute inset-0 hero-pattern" aria-hidden="true"></div>
            <span class="relative w-16 h-16 rounded-2xl bg-gradient-to-br from-yellow-300 to-red-500 text-blue-950 flex items-center justify-center mb-4 shadow-xl animate-float">{ic("book", "w-8 h-8")}</span>
            <p class="relative text-yellow-300 uppercase tracking-[0.2em] text-xs font-bold">Prospectus</p>
            <p class="relative text-3xl font-extrabold mt-1">Admission 2027-28</p>
            <p class="relative text-blue-100 mt-2">Trades, seats, eligibility, admission steps, documents, facilities and contact details.</p>
        </div>
        <div class="md:col-span-3 p-8 flex flex-col justify-center">
            <h2 class="text-2xl md:text-3xl font-extrabold text-gray-900">Subh Sneh ITI prospectus</h2>
            <p class="text-gray-600 mt-2">A printable PDF you can save on your phone or share on WhatsApp with your family.</p>
            <div class="flex flex-wrap gap-3 mt-6">
                <a href="{PROSPECTUS}" download class="btn-shine inline-flex items-center gap-2 bg-red-600 hover:bg-red-500 text-white font-bold px-6 py-3.5 rounded-xl shadow-lg">{ic("download", "w-5 h-5")}Download PDF{f" ({size} KB)" if size else ""}</a>
                <a href="{PROSPECTUS}" target="_blank" rel="noopener" class="inline-flex items-center gap-2 bg-white text-blue-900 border-2 border-blue-200 hover:border-blue-400 font-bold px-6 py-3 rounded-xl">{ic("photo", "w-5 h-5")}Open</a>
            </div>
        </div>
    </div>"""
    def doc_card(title, icon, items):
        return (f'<div class="reveal bg-white rounded-2xl shadow-md p-6 md:p-7 border-t-4 border-blue-800"><div class="flex items-center gap-3 mb-5">'
                f'<span class="w-12 h-12 rounded-xl bg-gradient-to-br from-blue-600 to-blue-900 text-white flex items-center justify-center">{ic(icon)}</span>'
                f'<h3 class="text-xl font-extrabold text-gray-900">{title}</h3></div>' + checks(items) + "</div>")
    lists = ('<div class="grid lg:grid-cols-2 gap-6">'
             + doc_card("For admission", "form", ["Aadhaar card", "Class 10 marksheet (class 8 for Sewing Technology)", "4 passport-size photos"])
             + doc_card("For the UP Government scholarship", "cash", ["Income certificate (latest, admission year)", "Online caste certificate", "Aadhaar card", "Admission registration number",
                                                                   "Admission fee slip", "Passport-size photograph", "High school certificate", "Bank account details"])
             + "</div>"
             + '<div class="mt-8 text-center print:hidden"><button type="button" onclick="window.print()" class="inline-flex items-center gap-2 bg-blue-800 hover:bg-blue-900 text-white font-bold px-6 py-3 rounded-xl shadow">'
             + ic("form", "w-5 h-5") + "Print this checklist</button></div>")
    links = related([(SCVT, "UP SCVT portal", "Online ITI admission (ITI code 2728)", "form"), (UP_SCHOLARSHIP, "UP scholarship portal", "Scholarship registration", "cash"),
                     (APPRENTICE, "Apprenticeship portal", "Find and apply for apprenticeships", "badge"), ("https://www.skillindiadigital.gov.in/", "Skill India Digital", "NCVT results and marksheets", "cap"),
                     (FORM, "Online admission form", "Subh Sneh ITI enquiry form", "pencil"), ("results.html", "Exams &amp; results", "How to check your ITI result", "star")], title="Useful links")
    links = links.replace('<a href="http', '<a target="_blank" rel="noopener" href="http')
    body = (hero_panel("Downloads", [HOME, CR_ADM], "Downloads", 'Prospectus &amp; <span class="text-gradient">admission checklists</span>',
                       "Download the Subh Sneh ITI prospectus for 2027-28 and check which documents to bring for admission and for the UP Government scholarship.",
                       "download", ["Prospectus PDF (2027-28)", "Admission documents checklist", "Scholarship documents checklist"], overlap=True)
            + overlap(pros)
            + section(heading("Checklists", "Documents to keep ready") + lists)
            + links + cta("Have a question about admission?")
            + rel("adm", "gov", "fitter", "elec", "sew", "contact"))
    return page(site, "downloads.html", [HOME, CR_ADM, ("Downloads", None)], body,
                title="ITI Prospectus 2027-28 & Document Checklist | Subh Sneh ITI",
                desc="Download the Subh Sneh Private ITI prospectus 2027-28 (PDF) and the documents checklist for ITI admission and the UP Government scholarship.")


# ====================================================================== results & toppers
def load_toppers():
    path = os.path.join(PUBLIC_DATA, "toppers.csv")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [{k.strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(f) if (r.get("name") or "").strip()]


def toppers_baked(rows):
    """Simple server-side copy (for Google); the shared script replaces it with the full cards."""
    if not rows:
        return ""
    by_year = {}
    for r in rows:
        by_year.setdefault(r.get("year", ""), []).append(r)
    out = []
    for y in sorted(by_year, reverse=True):
        lis = "".join(f'<li class="bg-white rounded-2xl shadow-md p-5 text-center"><p class="text-xl font-extrabold text-gray-900">{esc(r["name"])}</p>'
                      f'<p class="text-blue-800 font-bold">{esc(r.get("trade", ""))}</p><p class="text-2xl font-extrabold text-red-600">{esc(r.get("percentage", ""))}</p></li>'
                      for r in sorted(by_year[y], key=lambda r: int(r.get("rank") or 99) if (r.get("rank") or "").isdigit() else 99))
        out.append(f'<div class="mb-12"><h3 class="text-2xl font-extrabold text-gray-900 mb-5">Batch {esc(y)}</h3><ul class="grid sm:grid-cols-2 lg:grid-cols-4 gap-5">{lis}</ul></div>')
    return "".join(out)


RES_FAQ = [
    ("Where can I check my NCVT ITI result?", "On the Skill India Digital portal (skillindiadigital.gov.in): log in with the details it asks for, such as your registration or roll number and date of birth, and open the result section. Older e-certificates can be verified on ncvtmis.gov.in."),
    ("How do I get my ITI marksheet and certificate?", "You can download the marksheet and e-certificate from the portal once results are declared. The institute gives printed copies to trainees when they arrive."),
    ("Which exams do ITI trainees take?", "A computer-based test (CBT) for theory and a practical exam in the trade workshop. Fitter trainees have an exam at the end of every semester."),
    ("How do I pay the exam fee?", 'Current trainees can pay online by UPI. See the payment pages listed on this page, or ask at the office.'),
]


def results_page():
    rows = load_toppers()
    pay = related([("Exam_Fee_Payment_Portal_1.html", "CBT &amp; practical exam fee", "1st-year trainees", "cash"),
                   ("Exam_Fee_Payment_Portal_2.html", "CBT &amp; practical exam fee", "2nd-year trainees", "cash"),
                   ("final_board_exam_fee_2026_payment_portal.html", "Final board form fee 2026", "Final-year trainees", "cash")], title="")
    pay = pay.replace('<h2 class="text-2xl md:text-3xl font-extrabold text-gray-900 mb-6 reveal"></h2>', "").replace('class="container mx-auto px-4 pb-16 md:pb-24"', 'class=""')
    body = (hero_panel("Exams &amp; results", [HOME], "Exams &amp; results", 'ITI exams, results &amp; <span class="text-gradient">our toppers</span>',
                       "How NCVT exams work, how to check your ITI result and download your marksheet, and the trainees who topped each batch at Subh Sneh ITI.",
                       "star", ["CBT and practical exams", "Results on Skill India Digital", "Toppers of every batch"])
            + f'\n<section class="py-16 md:py-24" data-csv="data/toppers.csv" data-render="toppers"{"" if rows else " hidden"}><div class="relative container mx-auto px-4">'
            + heading("Toppers", "Our toppers") + f'<div data-target>{toppers_baked(rows)}</div></div></section>'
            + section(heading("Exams", "How ITI exams work") + cards([
                ("desktop", "CBT (theory)", "A computer-based test on trade theory, workshop calculation and science, and employability skills."),
                ("wrench", "Practical exam", "You complete a practical job in the trade workshop, assessed by examiners."),
                ("calendar", "When", "Exams follow the trade&rsquo;s schedule; Fitter trainees have an exam at the end of every semester."),
                ("badge", "Certificate", "Trainees who pass receive the National Trade Certificate from NCVT.")], cols="sm:grid-cols-2 lg:grid-cols-4"), bg="white")
            + section(heading("Results", "How to check your ITI result") + steps([
                ("Open Skill India Digital", '<a href="https://www.skillindiadigital.gov.in/" target="_blank" rel="noopener" class="text-blue-700 font-bold underline">skillindiadigital.gov.in</a>, the official portal for NCVT results.'),
                ("Log in", "Use the details the portal asks for, such as your registration or roll number and date of birth."),
                ("Open the result section", "View your result and download your marksheet and e-certificate as PDF files."),
                ("Collect printed copies", "The institute gives printed marksheets and certificates to trainees when they arrive.")])
                + '<div class="mt-8">' + note('Need to verify an older e-certificate? Use <a href="https://ncvtmis.gov.in/" target="_blank" rel="noopener" class="text-blue-700 font-bold underline">ncvtmis.gov.in</a>. Problems with your result? Contact the institute office, Monday to Saturday, 10 AM to 5:30 PM.', "bulb") + "</div>", narrow=True)
            + section('<div id="pay" class="relative -top-28" aria-hidden="true"></div>' + heading("Pay online", "Exam fee payment for current trainees", sub="Pay by UPI QR code or UPI ID, then fill in the form with your transaction ID.") + pay, bg="white")
            + section(heading("Questions", "Exams &amp; results: FAQ") + faq(RES_FAQ), narrow=True)
            + cta("Questions about exams or results?")
            + rel("adm", "place", "record", "fitter", "elec", "sew") + DATA_JS)
    return page(site, "results.html", [HOME, ("Exams &amp; results", None)], body,
                title="ITI Exams, Results & Toppers | Subh Sneh Private ITI Kanpur",
                desc="How NCVT ITI exams work, how to check your ITI result and download your marksheet on Skill India Digital, exam fee payment, and the toppers of Subh Sneh ITI.",
                schema=[faq_schema(RES_FAQ)])


# ====================================================================== fee payment pages
NEW_UPI, NEW_NAME = "paytmqr6u42xw@ptys", "Ms SUBH SNEHPRIVATE"
OLD_UPI = "9452619068@okbizaxis"
BANK = [("Account holder name", "Subh Sneh ITI"), ("Account number", "50357641505"), ("IFSC code", "IDIB000G622"), ("Bank name", "INDIAN BANK"), ("MICR", "226019175")]
REJECT = "Registration without a valid Payment Transaction ID will be automatically rejected."
PAYMENTS = [
    dict(rel="Exam_Fee_Payment_Portal_1.html", eb="1st-year trainees", h1="CBT &amp; Practical Exam Fee", sub="1st Year", amount="&#8377;1,715", amount_note="Including CBT &amp; practical exam fee",
         qr="image/PaymentQR/1st_Year.webp", upi=NEW_UPI, name=NEW_NAME, bank=False, form="https://forms.gle/6Zqys8rmSUiy6dn89", pay="&#8377;1,715"),
    dict(rel="Exam_Fee_Payment_Portal_2.html", eb="2nd-year trainees", h1="CBT &amp; Practical Exam Fee", sub="2nd Year", amount="&#8377;2,215", amount_note="Including CBT &amp; practical exam fee",
         qr="image/PaymentQR/2nd_Year.webp", upi=NEW_UPI, name=NEW_NAME, bank=False, form="https://forms.gle/BSpjYmLJGtLdxEe59", pay="&#8377;2,215"),
    dict(rel="final_board_exam_fee_2026_payment_portal.html", eb="NCVT ITI", h1="Final Board Form Fee", sub="2026", amount="&#8377;1,200", amount_note="Final board form fee",
         qr="image/PaymentQr.webp", upi=NEW_UPI, name=NEW_NAME, bank=False, form="https://forms.gle/yTjvEnZARWx2VmbS7", pay="&#8377;1,200"),
    dict(rel="final_board_exam_fee_payment_portal.html", eb="Final board exam", h1="Written &amp; CBT Final Board Exam Fee", sub="", amount="&#8377;500", amount_note="Written &amp; CBT final board exam fee",
         qr="image/90.webp", upi=OLD_UPI, name="", bank=True, form="", pay="&#8377;500"),
    dict(rel="iti_registration_fee_payment_portal.html", eb="Registration", h1="ITI Registration Fee", sub="", amount="&#8377;250 <span class=\"text-2xl\">(GN/OBC)</span><br>&#8377;150 <span class=\"text-2xl\">(SC/ST)</span>", amount_note="ITI registration fee",
         qr="image/90.webp", upi=OLD_UPI, name="", bank=True, form="", pay="&#8377;250 (GN/OBC) or &#8377;150 (SC/ST)"),
    dict(rel="placement_registration_fee_payment_portal.html", eb="Placement", h1="Placement Registration Fee", sub="", amount="&#8377;100", amount_note="Placement registration fee",
         qr="image/90.webp", upi=OLD_UPI, name="", bank=True, form="", pay="&#8377;100"),
    dict(rel="practical_exam_fee_payment_portal.html", eb="Final board exam", h1="Practical Final Board Exam Fee", sub="", amount="&#8377;1,500", amount_note="Practical final board exam fee",
         qr="image/90.webp", upi=OLD_UPI, name="", bank=True, form="", pay="&#8377;1,500"),
    dict(rel="Gallery/ncvt_cbt_exam_fee.html", eb="Session 2023", h1="CBT Exam Fee", sub="Session 2023", amount="&#8377;213", amount_note="CBT exam fee",
         qr="image/90.webp", upi=OLD_UPI, name="", bank=True, form="", pay="&#8377;213",
         after="Take a screenshot of the payment. The institute will provide a form to submit your information with the payment receipt."),
    dict(rel="Gallery/practical_exam_fee.html", eb="Session 2023", h1="Practical Exam Fee", sub="Session 2023", amount="&#8377;1,500", amount_note="Practical exam fee",
         qr="image/90.webp", upi=OLD_UPI, name="", bank=True, form="", pay="&#8377;1,500",
         after="Take a screenshot of the payment. The institute will provide a form to submit your information with the payment receipt."),
]

PAY_JS = """<script>
(function () {
    Array.prototype.forEach.call(document.querySelectorAll('[data-copy]'), function (b) {
        b.addEventListener('click', function () {
            var v = b.getAttribute('data-copy'), label = b.querySelector('[data-label]'), old = label.textContent;
            function done() { label.textContent = 'Copied!'; setTimeout(function () { label.textContent = old; }, 1800); }
            if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(v).then(done, function () { window.prompt('Copy this:', v); });
            else window.prompt('Copy this:', v);
        });
    });
    var c = document.getElementById('payConfirm'), f = document.getElementById('payForm');
    if (c && f) c.addEventListener('change', function () {
        f.classList.toggle('pointer-events-none', !c.checked); f.classList.toggle('opacity-50', !c.checked);
        f.setAttribute('aria-disabled', String(!c.checked)); f.tabIndex = c.checked ? 0 : -1;
    });
})();
</script>"""


def copy_btn(value, label="Copy"):
    return (f'<button type="button" data-copy="{value}" class="inline-flex items-center gap-1.5 flex-shrink-0 bg-blue-800 hover:bg-blue-900 text-white text-sm font-bold px-3 py-2 rounded-lg transition">'
            f'{ic("form", "w-4 h-4")}<span data-label>{label}</span></button>')


def pay_page(p):
    num = lambda n, title: (f'<div class="flex items-center gap-3 mb-5"><span class="w-10 h-10 rounded-full bg-gradient-to-br from-blue-700 to-blue-950 text-white font-extrabold flex items-center justify-center">{n}</span>'
                            f'<h2 class="text-xl md:text-2xl font-extrabold text-gray-900">{title}</h2></div>')
    li = lambda items: '<ol class="space-y-2 text-gray-700">' + "".join(f'<li class="flex gap-2"><span class="font-bold text-blue-900 flex-shrink-0">Step {i}:</span><span>{t}</span></li>' for i, t in enumerate(items, 1)) + "</ol>"
    qr = (f'<div class="reveal bg-white rounded-3xl shadow-xl p-6 md:p-8 border-t-4 border-blue-800">{num(1, "Scan the QR code")}'
          f'<img src="{p["qr"]}" alt="UPI QR code to pay Subh Sneh ITI" loading="lazy" class="mx-auto w-full max-w-[260px] h-auto rounded-2xl border border-gray-100 shadow-md mb-5">'
          + li(["Open your Paytm, GPay, PhonePe or any UPI app.", "Scan the QR code above.", f'Enter <strong>{p["pay"]}</strong> and pay.']) + "</div>")
    upi_steps = ["Copy the UPI ID above.", "Open your payment app and choose &ldquo;Pay to UPI ID&rdquo;."]
    if p["name"]:
        upi_steps.append(f'Verify the name: <em>{p["name"]}</em>.')
    upi_steps.append(f'Enter <strong>{p["pay"]}</strong> and pay.')
    upi = (f'<div class="reveal reveal-d1 bg-white rounded-3xl shadow-xl p-6 md:p-8 border-t-4 border-blue-800">{num(2, "Pay to the UPI ID")}'
           f'<div class="flex flex-col items-start gap-3 bg-blue-50 border border-blue-100 rounded-2xl p-4 mb-5"><span class="font-mono font-bold text-blue-950 text-lg">{p["upi"]}</span>{copy_btn(p["upi"], "Copy UPI ID")}</div>'
           + li(upi_steps) + "</div>")
    bank = ""
    if p["bank"]:
        rows = "".join(f'<div class="flex items-center justify-between gap-3 py-3 border-b border-gray-100 last:border-0"><span><span class="block text-xs uppercase tracking-wider text-gray-500">{k}</span>'
                       f'<span class="block font-mono font-bold text-gray-900 text-lg">{v}</span></span>{copy_btn(v) if k in ("Account number", "IFSC code") else ""}</div>' for k, v in BANK)
        bank = (f'<div class="reveal reveal-d2 bg-white rounded-3xl shadow-xl p-6 md:p-8 border-t-4 border-blue-800">{num(3, "Bank transfer")}<div class="mb-5">{rows}</div>'
                + li(["Use these bank details in the bank transfer section of your payment app or net banking.", f'Pay <strong>{p["pay"]}</strong>.']) + "</div>")
    methods = f'<div class="grid {"lg:grid-cols-3" if bank else "md:grid-cols-2"} gap-6 items-start">{qr}{upi}{bank}</div>'
    if p["form"]:
        final = f"""
    <div class="reveal max-w-3xl mx-auto bg-white rounded-3xl shadow-xl p-6 md:p-8 border-2 border-red-200">
        <h2 class="text-xl md:text-2xl font-extrabold text-gray-900 mb-3">Final step: verification</h2>
        <p class="flex gap-3 items-start bg-red-50 text-red-800 rounded-2xl p-4 mb-5">{ic("shield", "w-6 h-6 flex-shrink-0")}<span><strong>IMPORTANT:</strong> {REJECT}</span></p>
        <label class="flex gap-3 items-start cursor-pointer text-gray-800 mb-6"><input type="checkbox" id="payConfirm" class="mt-1 w-5 h-5 accent-blue-800 flex-shrink-0">
            <span>I have paid {p["pay"]} and I have the Transaction ID / Screenshot of the Payment ready to enter in the form.</span></label>
        <a id="payForm" href="{p["form"]}" target="_blank" rel="noopener" aria-disabled="true" tabindex="-1" class="pointer-events-none opacity-50 btn-shine inline-flex w-full sm:w-auto items-center justify-center gap-2 bg-red-600 hover:bg-red-500 text-white font-bold px-6 py-4 rounded-xl shadow-lg transition">{ic("form", "w-5 h-5")}Fill Registration Form</a>
    </div>"""
    else:
        after = p.get("after", "Keep the Transaction ID / screenshot of your payment.")
        final = f'<div class="max-w-3xl mx-auto">{note("<strong>After paying:</strong> " + after, "check", "green")}</div>'
    help_ = f"""
    <div class="reveal max-w-3xl mx-auto mt-8 flex flex-col sm:flex-row items-center justify-center gap-3 text-center">
        <span class="text-gray-700 font-semibold">Problem with the payment?</span>
        <a href="tel:+918840315353" class="inline-flex items-center gap-2 bg-blue-900 text-white font-bold px-5 py-3 rounded-xl">{ic("phone", "w-5 h-5")}Call 8840315353</a>
        <a href="{wa_url()}" target="_blank" rel="noopener" class="inline-flex items-center gap-2 bg-green-700 text-white font-bold px-5 py-3 rounded-xl">{wa_icon()}WhatsApp</a>
    </div>"""
    sub = f' <span class="text-yellow-300">{p["sub"]}</span>' if p["sub"] else ""
    head = f"""
<section class="relative overflow-hidden text-white">
    <div class="absolute inset-x-0 top-0 bottom-2 bg-gradient-to-br from-blue-950 via-blue-900 to-blue-700" aria-hidden="true"></div>
    <div class="absolute inset-x-0 top-0 bottom-2 hero-pattern" aria-hidden="true"></div>
    <div class="absolute -top-24 -right-24 w-96 h-96 bg-red-500/30 rounded-full blur-3xl" aria-hidden="true"></div>
    <div class="relative container mx-auto px-4 pt-8 md:pt-12 pb-28 md:pb-36 grid lg:grid-cols-5 gap-8 items-center">
        <div class="lg:col-span-3">
            <nav aria-label="Breadcrumb" class="text-sm text-blue-200 mb-5 hero-in"><a href="/" class="inline-block py-1 px-1 -mx-1 hover:text-white">Home</a> <span class="mx-1">&rsaquo;</span> <a href="results.html#pay" class="inline-block py-1 px-1 -mx-1 hover:text-white">Pay fees</a> <span class="mx-1">&rsaquo;</span> <span class="text-white font-semibold">{re.sub(r"<[^>]+>", "", p["h1"])}</span></nav>
            {eyebrow("Fee payment &middot; " + p["eb"], dark=True)}
            <h1 class="text-3xl md:text-5xl font-extrabold leading-tight mb-4 hero-in hero-in-2">{p["h1"]}{sub}</h1>
            <p class="text-lg text-blue-100 max-w-xl hero-in hero-in-3">Pay by UPI QR code{", UPI ID or bank transfer" if p["bank"] else " or UPI ID"}{", then fill in the registration form with your transaction ID" if p["form"] else ""}.</p>
        </div>
        <div class="lg:col-span-2 hero-in hero-in-3">
            <div class="relative bg-white text-gray-900 rounded-3xl shadow-2xl p-6 md:p-8 text-center">
                <p class="text-xs uppercase tracking-[0.2em] font-bold text-red-600">Amount to pay</p>
                <p class="text-5xl font-extrabold text-blue-950 mt-2 leading-tight">{p["amount"]}</p>
                <p class="text-gray-600 mt-2">{p["amount_note"]}</p>
            </div>
        </div>
    </div>
    <svg class="absolute -bottom-px left-0 w-full h-12 md:h-20 text-gray-50" viewBox="0 0 1440 80" preserveAspectRatio="none" aria-hidden="true"><path fill="currentColor" d="M0,48 C240,84 480,84 720,58 C960,32 1200,14 1440,38 L1440,80 L0,80 Z"/></svg>
</section>"""
    body = head + overlap(methods) + section(final + help_, pad="py-12 md:py-16") + PAY_JS
    return page(site, p["rel"], [HOME, ("Pay fees", "https://subhsnehiti.com/results.html#pay"), (re.sub(r"<[^>]+>", "", p["h1"]), None)], body,
                noindex=True)  # payment instructions for current trainees: keep them out of search results


# ====================================================================== about: key facts (entity page for Google and AI answers)
ABOUT_FAQ = [
    ("Is Subh Sneh ITI a government or a private ITI?", "Subh Sneh ITI is a private ITI (Subh Sneh Private ITI) in Govind Nagar, Kanpur. Its certificates are issued by the council (NCVT or SCVT), not by the institute, so they are treated the same as government ITI certificates for the same trade."),
    ("Is Subh Sneh ITI NCVT approved?", "Yes. The Fitter and Electrician trades at Subh Sneh Private ITI are approved by NCVT (National Council for Vocational Training, DGT, Government of India), and the institute&rsquo;s NCVT MIS ITI code is PU09002115. Trainees in these trades take the All India Trade Test and receive the National Trade Certificate (NTC). Quote the code PU09002115 when you check the institute on the official DGT/NCVT portals."),
    ("Is Subh Sneh ITI recognised?", f'Yes. The Fitter and Electrician trades are NCVT-approved (NCVT MIS ITI code PU09002115), and the institute&rsquo;s UP SCVT ITI code is 2728, which you choose during online admission on the <a href="{SCVT}" target="_blank" rel="noopener" class="text-blue-700 font-bold underline">UP SCVT portal</a>.'),
    ("When was Subh Sneh ITI established?", "Subh Sneh ITI has been running in Govind Nagar, Kanpur since 2012."),
    ("Which trades does Subh Sneh ITI offer?", "Fitter (2 years, 60 seats) and Electrician (2 years, 40 seats) for class 10 pass students, and Sewing Technology (1 year, 40 seats) for class 8 pass students. COPA (1 year) is offered through a partner ITI, and the institute&rsquo;s own COPA seats are coming soon. All trades are open to girls and boys."),
    ("Who is the principal of Subh Sneh ITI?", "Sneh Sachan is the principal of Subh Sneh Private ITI."),
    ("Where is Subh Sneh ITI?", "126/28 S Block, Govind Nagar, Kanpur, Uttar Pradesh 208006, near Nandlal Chauraha. It is about 1 km from Govindpuri railway station, 1.5 km from Baradevi metro station and 5 km from Kanpur Central."),
    ("Is Subh Sneh ITI the same as NSTI Kanpur in Govind Nagar?", "No. Subh Sneh Private ITI is a private ITI at 126/28 S Block, near Nandlal Chauraha. NSTI Kanpur (National Skill Training Institute) is a separate central government institute near CTI Chauraha."),
    ("How can I contact Subh Sneh ITI?", "Call 8840315353 (also 7668045002 and 6388880489) or WhatsApp 6388880489, email subhsnehiti@gmail.com, or visit the office from Monday to Saturday, 10:00 AM to 5:30 PM."),
]
ABOUT_FACTS = [
    ("Full name", "Subh Sneh Private ITI (SUBH SNEH I.T.I.)"),
    ("Type", "Private Industrial Training Institute (ITI)"),
    ("Recognition", "NCVT-approved Fitter and Electrician trades (DGT, Government of India)"),
    ("NCVT MIS ITI code", "PU09002115"),
    ("UP SCVT ITI code", "2728 (choose this code for online admission on the UP SCVT portal)"),
    ("Established", "2012"),
    ("Trades", 'Fitter (2 years), Electrician (2 years), Sewing Technology (1 year); COPA (1 year) through a partner ITI'),
    ("Seats (2026-27)", "Fitter 60, Electrician 40, Sewing Technology 40"),
    ("Admission 2027-28", 'June 2027 to 28 August 2027: online through UP SCVT, or management seats at the institute. <a href="fee.html" class="text-blue-700 font-bold underline">Admission details</a>'),
    ("Open to", "Girls and boys, in all trades"),
    ("Principal", "Sneh Sachan"),
    ("Placement", 'Placement cell, campus interviews and job fairs: 25+ companies at Rojgar Mela 2025, 20+ at the Mega Job Fair 2026. <a href="ins_placement.html" class="text-blue-700 font-bold underline">Campus placement</a>'),
    ("Scholarship", 'The UP Government scholarship reimburses approximately the whole tuition fee for eligible students. <a href="gov_scholarship.html" class="text-blue-700 font-bold underline">Scholarship</a>'),
    ("Address", "126/28 S Block, Govind Nagar, Kanpur, Uttar Pradesh 208006 (near Nandlal Chauraha)"),
    ("How to reach", "About 1 km from Govindpuri railway station, 1.5 km from Baradevi metro and 5 km from Kanpur Central"),
    ("Phone", '<a href="tel:+918840315353" class="font-bold text-blue-800">8840315353</a>, 7668045002, 6388880489'), ("WhatsApp", '<a href="https://wa.me/916388880489" class="font-bold text-blue-800">6388880489</a>'),
    ("Email", '<a href="mailto:subhsnehiti@gmail.com" class="font-bold text-blue-800">subhsnehiti@gmail.com</a>'),
    ("Office hours", "Monday to Saturday, 10:00 AM to 5:30 PM"),
]


def about_page():
    trades = compare_table(["Trade", "Duration", "Eligibility", "Seats (2026-27)", "Recognition"], [
        ('<a href="fitter.html" class="inline-block py-1.5 text-blue-800 underline">ITI Fitter</a>', "2 years (4 semesters)", "Class 10 pass with Science", "60", "NCVT"),
        ('<a href="electrician.html" class="inline-block py-1.5 text-blue-800 underline">ITI Electrician</a>', "2 years", "Class 10 pass with Science", "40", "NCVT"),
        ('<a href="sewing.html" class="inline-block py-1.5 text-blue-800 underline">Sewing Technology</a>', "1 year", "Class 8 pass", "40", "ITI vocational trade"),
        ('<a href="copa.html" class="inline-block py-1.5 text-blue-800 underline">COPA (Computer)</a>', "1 year", "Class 10 pass", "Through a partner ITI; own seats coming soon", "NCVT")])
    body = (hero("About", [HOME], "About us", 'About <span class="text-gradient">Subh Sneh Private ITI</span>, Kanpur',
                 "Subh Sneh Private ITI is a private Industrial Training Institute in Govind Nagar, Kanpur, running since 2012. It trains Fitters, Electricians and Sewing Technology students, with a placement cell and UP Government scholarship support.",
                 img=("image/home/building-1000.webp", "Subh Sneh Private ITI building at 126/28 S Block, Govind Nagar, Kanpur", 1000, 646), overlap=True,
                 floats=[("star", "Since 2012", "Govind Nagar, Kanpur"), ("badge", "SCVT 2728", "ITI code")])
            + overlap(fact_cards([("calendar", "Established", "2012"), ("badge", "NCVT MIS code", "PU09002115"), ("form", "UP SCVT ITI code", "2728"), ("wrench", "Trades", "Fitter, Electrician, Sewing, COPA")]))
            + section(heading("Key facts", "Subh Sneh ITI at a glance") + compare_table(["Fact", "Subh Sneh Private ITI"], ABOUT_FACTS), narrow=True)
            + section(heading("Trades", "Trades, duration and seats") + trades, bg="white")
            + section(heading("Campus", "Facilities") + chips(["Fitter workshop and engine training", "Electrical lab", "Sewing lab", "Computer lab with free Wi-Fi",
                                                               "Free library", "Free yoga classes", "Health check-up camps and first aid", "Student council and clubs", "Power backup"], "check"))
            + section(heading("Placements", "Companies where our trainees have been placed") + chips([a for _s, a in site.logos], "briefcase"), bg="white")
            + section(heading("Questions", "About Subh Sneh ITI: FAQ") + faq(ABOUT_FAQ), narrow=True)
            + cta("Visit Subh Sneh ITI")
            + rel("why", "adm", "place", "fac", "reviews", "contact"))
    schema = [{"@context": "https://schema.org", "@type": "AboutPage", "url": BASE + "about.html", "name": "About Subh Sneh Private ITI",
               "inLanguage": "en", "mainEntity": {"@id": ORG_ID}}, ORG_SCHEMA, faq_schema(ABOUT_FAQ)]
    return page(site, "about.html", [HOME, ("About us", None)], body, schema=schema,
                title="About Subh Sneh Private ITI, Kanpur: Key Facts & Trades",
                desc="Key facts about Subh Sneh Private ITI, Govind Nagar, Kanpur: since 2012, NCVT MIS code PU09002115, UP SCVT code 2728, NCVT Fitter and Electrician trades, seats and contact.")


# ====================================================================== 404 page (served by .htaccess ErrorDocument for any missing URL)
def not_found_page():
    links = related([("fitter.html", "ITI Fitter", "2 years, class 10 pass", "wrench"), ("electrician.html", "ITI Electrician", "2 years, class 10 pass", "bolt"),
                     ("sewing.html", "Sewing Technology", "1 year, class 8 pass", "scissors"), ("fee.html", "Admission &amp; fees", "Admission 2027-28", "form"),
                     ("downloads.html", "Prospectus &amp; downloads", "Prospectus 2027-28", "download"), ("hindi.html", "हिंदी में जानकारी", "Information in Hindi", "chat")], title="Popular pages")
    body = (f"""
<section class="relative overflow-hidden text-white">
    <div class="absolute inset-0 bg-gradient-to-br from-blue-950 via-blue-900 to-blue-700" aria-hidden="true"></div>
    <div class="absolute inset-0 hero-pattern" aria-hidden="true"></div>
    <div class="relative container mx-auto px-4 py-16 md:py-24 text-center">
        <p class="text-7xl md:text-9xl font-extrabold text-gradient leading-none">404</p>
        <h1 class="text-3xl md:text-5xl font-extrabold mt-4">Sorry, this page is not here</h1>
        <p class="text-lg text-blue-100 mt-4 max-w-xl mx-auto">The link may be old or mistyped. Use the links below, or call us on 8840315353. <span lang="hi">यह पेज उपलब्ध नहीं है।</span></p>
        <div class="flex flex-wrap justify-center gap-3 mt-8">
            <a href="/" class="btn-shine inline-flex items-center gap-2 bg-red-600 hover:bg-red-500 text-white font-bold px-6 py-3.5 rounded-xl shadow-lg">{ic("arrow", "w-5 h-5")}Go to the homepage</a>
            <a href="contact.html" class="inline-flex items-center gap-2 bg-white text-blue-900 font-bold px-6 py-3.5 rounded-xl shadow-lg">{ic("pin", "w-5 h-5")}Contact &amp; location</a>
        </div>
    </div>
</section>""" + '\n<div class="pt-12">' + links + "</div>")
    doc = page(site, "404.html", [HOME, ("Page not found", None)], body, title="Page not found | Subh Sneh Private ITI",
               desc="The page you were looking for is not on the Subh Sneh Private ITI website.", noindex=True)
    # this page is shown at any missing address (even inside folders), so every local link must start from the site root
    return re.sub(r'\b(href|src)="(?!https?:|/|#|tel:|mailto:|data:|javascript:)', r'\1="/', doc)


# ====================================================================== admission enquiry form (replaced the Google Form on 2026-12-02)
# Saved to the institute's Google Sheet by all/forms.js + the Apps Script in _src/forms/ (see _src/forms/SETUP.md).
# The option values below are what lands in the sheet; keep them in step with ALLOWED in _src/forms/apps-script/Code.gs.
ENQ_TRADES = [("Fitter", "Fitter", "फिटर", "2 years · class 10 pass", "wrench"),
              ("Electrician", "Electrician", "इलेक्ट्रीशियन", "2 years · class 10 pass", "bolt"),
              ("Sewing Technology", "Sewing Technology", "सीविंग टेक्नोलॉजी", "1 year · class 8 pass", "scissors"),
              ("COPA", "COPA (Computer)", "कोपा (कंप्यूटर)", "1 year · class 10 pass", "desktop"),
              ("Not sure", "Not sure yet", "अभी तय नहीं", "Help me choose", "chat")]
ENQ_CLASSES = [("Class 8 pass", "8वीं पास"), ("Class 10 pass", "10वीं पास"), ("Class 12 pass", "12वीं पास"),
               ("Diploma / graduate", "डिप्लोमा / ग्रेजुएट"), ("Appearing in class 10 or 12", "परीक्षा दे रहे हैं")]
ENQ_TOPICS = [("Admission & eligibility", "एडमिशन और योग्यता"), ("Fees & scholarship", "फीस और छात्रवृत्ति"), ("Trade & course details", "ट्रेड और कोर्स"),
              ("Placement & jobs", "प्लेसमेंट और नौकरी"), ("Campus & facilities", "कैंपस और सुविधाएँ")]
ENQ_FAQ = [("Is this the final admission?", "No. This form is an enquiry. After you send it, our admission team calls you, answers your questions and helps you take admission online on the "
            "UP SCVT portal (ITI code 2728) or for a management seat at the institute."),
           ("Do I have to pay anything to fill this form?", "No. Filling the enquiry form is free."),
           ("When will the institute call me?", "Within one working day, Monday to Saturday between 10 AM and 5:30 PM. You can also call 8840315353 or send a WhatsApp message to 6388880489."),
           ("Can I fill the form in Hindi?", 'Yes. You can type your name and address in Hindi or English. <span lang="hi">हाँ, आप नाम और पता हिंदी में भी लिख सकते हैं।</span>')]

_INP = ("ss-input w-full px-4 py-3 border border-gray-300 bg-gray-50 text-gray-900 placeholder-gray-400 focus:outline-none "
        "focus:border-blue-600 focus:ring-2 focus:ring-blue-600/20 focus:bg-white transition")
_LBL = "block font-bold text-gray-900"


def _hi(text):
    return f'<span lang="hi" class="block text-sm font-medium text-gray-500">{text}</span>'


def _err(fid, name):
    return f'<p id="{fid}" data-err="{name}" class="hidden mt-1.5 text-sm font-semibold text-red-600" hidden></p>'


def _pill(kind, name, value, hi=None, checked=False):
    hi_html = f' <span lang="hi" class="opacity-80 font-medium">· {hi}</span>' if hi else ""
    return (f'<label class="cursor-pointer"><input type="{kind}" name="{name}" value="{esc(value)}" class="peer sr-only"{" checked" if checked else ""}>'
            '<span class="inline-block px-4 py-2.5 rounded-full border-2 border-gray-200 bg-white text-gray-700 font-semibold text-sm leading-snug transition '
            'hover:border-blue-300 peer-checked:border-blue-700 peer-checked:bg-blue-700 peer-checked:text-white peer-focus-visible:ring-4 peer-focus-visible:ring-blue-600/30">'
            f'{esc(value)}{hi_html}</span></label>')


def _trade_card(value, label, hi, sub, icon):
    return (f'<label class="relative cursor-pointer"><input type="checkbox" name="trades" value="{esc(value)}" class="peer sr-only">'
            '<span class="flex h-full flex-col gap-0.5 rounded-2xl border-2 border-gray-200 bg-white p-3 md:p-4 transition hover:border-blue-300 '
            'peer-checked:border-blue-700 peer-checked:bg-blue-50 peer-focus-visible:ring-4 peer-focus-visible:ring-blue-600/30">'
            f'<span class="w-10 h-10 rounded-xl bg-blue-100 text-blue-800 flex items-center justify-center mb-2">{ic(icon, "w-5 h-5")}</span>'
            f'<span class="font-extrabold text-gray-900 leading-tight">{label}</span><span lang="hi" class="text-sm text-gray-600">{hi}</span>'
            f'<span class="text-xs text-gray-500 mt-1">{sub}</span></span>'
            f'<span class="absolute top-2.5 right-2.5 hidden peer-checked:flex w-6 h-6 rounded-full bg-blue-700 text-white items-center justify-center" aria-hidden="true">{ic("check", "w-4 h-4")}</span></label>')


def _phone_input(fid, name, placeholder):
    return ('<div class="flex mt-2"><span class="inline-flex items-center px-3 rounded-l-xl border border-r-0 border-gray-300 bg-gray-100 text-gray-600 font-semibold" aria-hidden="true">+91</span>'
            f'<input type="tel" id="{fid}" name="{name}" inputmode="numeric" autocomplete="tel-national" placeholder="{placeholder}" aria-describedby="{fid}-err" class="{_INP} rounded-r-xl min-w-0"></div>'
            + _err(f"{fid}-err", name))


def enquiry_page():
    hr = '<hr class="my-7 border-gray-100">'
    badges = "".join(f'<span class="inline-flex items-center gap-1.5 bg-white/10 border border-white/20 backdrop-blur px-3 py-1 rounded-full text-sm font-semibold">{ic(i, "w-4 h-4 text-yellow-300")}{t}</span>'
                     for i, t in (("check", "Free, no fee"), ("clock", "Takes 2 minutes"), ("chat", 'Hindi or English · <span lang="hi">हिंदी या English</span>')))
    top = f"""
<section class="relative overflow-hidden text-white">
    <div class="absolute inset-0 bg-gradient-to-br from-blue-950 via-blue-900 to-blue-700" aria-hidden="true"></div>
    <div class="absolute inset-0 hero-pattern" aria-hidden="true"></div>
    <div class="absolute -top-24 -right-24 w-96 h-96 bg-red-500/30 rounded-full blur-3xl" aria-hidden="true"></div>
    <div class="relative container mx-auto px-4 pt-8 md:pt-12 pb-28 md:pb-36">
        <nav aria-label="Breadcrumb" class="text-sm text-blue-200 mb-5 hero-in"><a href="/" class="inline-block py-1 px-1 -mx-1 hover:text-white transition">Home</a> <span class="mx-1">&rsaquo;</span> <a href="fee.html" class="inline-block py-1 px-1 -mx-1 hover:text-white transition">Admission</a> <span class="mx-1">&rsaquo;</span> <span class="text-white font-semibold">Enquiry form</span></nav>
        {eyebrow("Admission 2027-28", dark=True)}
        <h1 class="text-4xl md:text-5xl font-extrabold leading-tight hero-in hero-in-2">Admission enquiry form</h1>
        <p lang="hi" class="text-xl md:text-2xl font-bold text-yellow-300 mt-2 hero-in hero-in-2">एडमिशन पूछताछ फॉर्म</p>
        <p class="text-lg text-blue-100 leading-relaxed max-w-2xl mt-4 hero-in hero-in-3">Fill in this short form and our admission team will call you back within one working day. Fitter, Electrician, Sewing Technology and COPA.</p>
        <div class="flex flex-wrap gap-2 mt-6 hero-in hero-in-4">{badges}</div>
    </div>
    <svg class="absolute -bottom-px left-0 w-full h-12 md:h-20 text-gray-50" viewBox="0 0 1440 80" preserveAspectRatio="none" aria-hidden="true"><path fill="currentColor" d="M0,48 C240,84 480,84 720,58 C960,32 1200,14 1440,38 L1440,80 L0,80 Z"/></svg>
</section>"""

    fields = f"""
            <div data-ss-fields>
                <div class="mb-6"><h2 class="text-2xl md:text-3xl font-extrabold text-gray-900">Your details</h2>
                    <p class="text-gray-600 text-sm mt-1">Fields marked <span class="text-red-600 font-bold">*</span> are required · <span lang="hi"><span class="text-red-600 font-bold">*</span> वाले खाने ज़रूरी हैं</span></p></div>
                <div style="position:absolute;left:-9999px;top:auto;width:1px;height:1px;overflow:hidden" aria-hidden="true"><label for="enq-website">Website</label><input type="text" id="enq-website" name="website" tabindex="-1" autocomplete="off"></div>
                <div class="grid sm:grid-cols-2 gap-5">
                    <div class="sm:col-span-2">
                        <label for="enq-name" class="{_LBL}">Student&rsquo;s full name <span class="text-red-600">*</span>{_hi("छात्र का पूरा नाम")}</label>
                        <input type="text" id="enq-name" name="name" autocomplete="name" autocapitalize="words" spellcheck="false" maxlength="60" placeholder="e.g. Ramesh Kumar" aria-describedby="enq-name-err" class="{_INP} rounded-xl mt-2">
                        {_err("enq-name-err", "name")}
                    </div>
                    <div>
                        <label for="enq-mobile" class="{_LBL}">Mobile number <span class="text-red-600">*</span>{_hi("मोबाइल नंबर")}</label>
                        {_phone_input("enq-mobile", "mobile", "10-digit mobile number")}
                    </div>
                    <fieldset>
                        <legend class="{_LBL}">Who is filling this form?{_hi("यह फॉर्म कौन भर रहा है?")}</legend>
                        <div class="flex flex-wrap gap-2 mt-2">{_pill("radio", "role", "Student", "छात्र", checked=True)}{_pill("radio", "role", "Parent / guardian", "अभिभावक")}</div>
                    </fieldset>
                    <div class="sm:col-span-2">
                        <label class="inline-flex items-start gap-3 cursor-pointer"><input type="checkbox" name="wa_same" checked class="mt-0.5 w-5 h-5 accent-green-700 flex-shrink-0"><span class="text-gray-800">WhatsApp is on this same number<span lang="hi" class="block text-sm text-gray-500">इसी नंबर पर व्हाट्सऐप है</span></span></label>
                        <div data-ss-wa-field class="hidden mt-4 max-w-sm" hidden>
                            <label for="enq-whatsapp" class="{_LBL}">WhatsApp number <span class="text-red-600">*</span>{_hi("व्हाट्सऐप नंबर")}</label>
                            {_phone_input("enq-whatsapp", "whatsapp", "10-digit WhatsApp number")}
                        </div>
                    </div>
                </div>
                {hr}
                <fieldset data-group="trades" aria-describedby="enq-trades-err">
                    <legend class="{_LBL}">Which trade do you want to join? <span class="text-red-600">*</span>{_hi("आप कौन सा ट्रेड करना चाहते हैं? (एक से ज़्यादा चुन सकते हैं)")}</legend>
                    <div class="grid grid-cols-2 sm:grid-cols-3 gap-3 mt-3">{"".join(_trade_card(*t) for t in ENQ_TRADES)}</div>
                    {_err("enq-trades-err", "trades")}
                </fieldset>
                <fieldset data-group="qualification" role="radiogroup" aria-describedby="enq-qualification-err" class="mt-6">
                    <legend class="{_LBL}">Highest class passed <span class="text-red-600">*</span>{_hi("आपने कौन सी कक्षा पास की है?")}</legend>
                    <div class="flex flex-wrap gap-2 mt-3">{"".join(_pill("radio", "qualification", v, h) for v, h in ENQ_CLASSES)}</div>
                    {_err("enq-qualification-err", "qualification")}
                </fieldset>
                <div data-ss-hint class="hidden mt-5 flex gap-3 rounded-2xl bg-amber-50 border border-amber-200 p-4 text-amber-900" hidden>
                    {ic("bulb", "w-6 h-6 flex-shrink-0")}<p><strong>Fitter, Electrician and COPA need class 10 pass</strong> (Fitter and Electrician with Science). With class 8 pass you can join Sewing Technology. We will guide you on the call.
                    <span lang="hi" class="block mt-1 text-sm">फिटर, इलेक्ट्रीशियन और कोपा के लिए 10वीं पास होना ज़रूरी है। 8वीं पास छात्र सीविंग टेक्नोलॉजी में एडमिशन ले सकते हैं।</span></p>
                </div>
                {hr}
                <div class="grid sm:grid-cols-3 gap-5">
                    <div class="sm:col-span-2">
                        <label for="enq-address" class="{_LBL}">Village / area and city <span class="text-red-600">*</span>{_hi("गाँव / मोहल्ला और शहर")}</label>
                        <input type="text" id="enq-address" name="address" autocomplete="address-line1" maxlength="200" placeholder="e.g. Govind Nagar, Kanpur" aria-describedby="enq-address-err" class="{_INP} rounded-xl mt-2">
                        {_err("enq-address-err", "address")}
                    </div>
                    <div>
                        <label for="enq-pin" class="{_LBL}">PIN code <span class="font-normal text-gray-500">(optional)</span>{_hi("पिन कोड (वैकल्पिक)")}</label>
                        <input type="text" id="enq-pin" name="pin" inputmode="numeric" autocomplete="postal-code" maxlength="6" placeholder="208006" aria-describedby="enq-pin-err" class="{_INP} rounded-xl mt-2">
                        {_err("enq-pin-err", "pin")}
                    </div>
                </div>
                {hr}
                <fieldset>
                    <legend class="{_LBL}">What would you like to know? <span class="font-normal text-gray-500">(optional)</span>{_hi("आप क्या जानना चाहते हैं? (वैकल्पिक)")}</legend>
                    <div class="flex flex-wrap gap-2 mt-3">{"".join(_pill("checkbox", "topics", v, h) for v, h in ENQ_TOPICS)}</div>
                </fieldset>
                <div class="grid sm:grid-cols-3 gap-5 mt-6">
                    <div class="sm:col-span-2">
                        <label for="enq-message" class="{_LBL}">Your question <span class="font-normal text-gray-500">(optional)</span>{_hi("आपका सवाल (वैकल्पिक)")}</label>
                        <textarea id="enq-message" name="message" rows="3" maxlength="1000" aria-describedby="enq-message-err" class="{_INP} rounded-xl mt-2" placeholder="Type in Hindi or English"></textarea>
                        {_err("enq-message-err", "message")}
                    </div>
                    <div>
                        <label for="enq-time" class="{_LBL}">Best time to call{_hi("कॉल करने का सही समय")}</label>
                        <select id="enq-time" name="call_time" class="{_INP} rounded-xl mt-2">
                            <option value="Any time">Any time · कभी भी</option>
                            <option value="Morning (10 AM - 1 PM)">Morning, 10 AM &ndash; 1 PM · सुबह</option>
                            <option value="Afternoon (1 PM - 5:30 PM)">Afternoon, 1 &ndash; 5:30 PM · दोपहर</option>
                        </select>
                    </div>
                </div>
                {hr}
                <div class="rounded-2xl bg-gray-50 border border-gray-200 p-4">
                    <label class="flex items-start gap-3 cursor-pointer"><input type="checkbox" name="consent" aria-describedby="enq-consent-err" class="mt-0.5 w-5 h-5 accent-blue-800 flex-shrink-0"><span class="text-gray-800">I agree that Subh Sneh ITI may call me or send me a WhatsApp message about admission (<a href="privacy.html" target="_blank" class="text-blue-800 underline">privacy policy</a>). <span class="text-red-600">*</span><span lang="hi" class="block text-sm text-gray-600">मैं सहमत हूँ कि शुभ स्नेह आईटीआई एडमिशन के बारे में मुझे कॉल या व्हाट्सऐप कर सकता है।</span></span></label>
                    {_err("enq-consent-err", "consent")}
                </div>
                <div data-ss-fail class="hidden mt-5 rounded-2xl bg-amber-50 border border-amber-200 p-4 text-amber-900" role="alert" hidden>
                    <p class="font-bold">Your enquiry could not be sent right now. · <span lang="hi">अभी नहीं भेजा जा सका।</span></p>
                    <p class="text-sm mt-1">Check your internet and press the button again, or send the same details on WhatsApp with one tap.</p>
                    <a data-ss-wa-fail href="{wa_url()}" target="_blank" rel="noopener" class="mt-3 inline-flex items-center gap-2 bg-green-700 hover:bg-green-600 text-white font-bold px-5 py-3 rounded-xl">{wa_icon()}Send on WhatsApp</a>
                </div>
                <div class="mt-6 flex flex-col sm:flex-row sm:items-center gap-4">
                    <button type="submit" data-ss-submit class="btn-shine inline-flex items-center justify-center gap-2 bg-red-600 hover:bg-red-500 disabled:opacity-70 disabled:cursor-wait text-white font-extrabold text-lg px-8 py-4 rounded-xl shadow-lg shadow-red-900/20 transition">
                        <svg data-ss-spinner class="hidden w-5 h-5 animate-spin" hidden viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="3" opacity=".3"/><path d="M22 12a10 10 0 00-10-10" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>
                        <span data-ss-label data-wa-label="Send on WhatsApp · व्हाट्सऐप पर भेजें">Submit enquiry · भेजें</span>
                    </button>
                    <p class="text-sm text-gray-500 flex gap-2 items-start">{ic("shield", "w-5 h-5 flex-shrink-0 text-green-700")}<span>Your details are used only to contact you about admission. We never share or sell them.</span></p>
                </div>
                <p data-ss-wa-note class="hidden mt-3 text-sm text-gray-600" hidden>WhatsApp will open with your details already typed. Just press Send. <span lang="hi">व्हाट्सऐप में आपकी जानकारी लिखी हुई खुलेगी, बस Send दबाएँ।</span></p>
            </div>"""

    done = f"""
            <div data-ss-done class="hidden text-center py-4 md:py-8" hidden>
                <span class="mx-auto w-16 h-16 rounded-full bg-green-100 text-green-700 flex items-center justify-center mb-4">{ic("check", "w-8 h-8")}</span>
                <h2 data-ss-focus class="text-2xl md:text-3xl font-extrabold text-gray-900 outline-none">Thank you! We have received your enquiry.</h2>
                <p lang="hi" class="text-lg font-bold text-blue-900 mt-1">धन्यवाद! आपकी जानकारी हमें मिल गई है।</p>
                <p data-ss-ref-row class="hidden mt-5 inline-flex flex-col items-center rounded-2xl bg-blue-50 border border-blue-100 px-6 py-3" hidden><span class="text-xs uppercase tracking-wider text-gray-500">Enquiry number · <span lang="hi">पूछताछ नंबर</span></span><strong data-ss-ref class="text-2xl font-extrabold text-blue-900 tracking-wide"></strong></p>
                <p class="text-gray-700 mt-5 max-w-lg mx-auto">Our admission team will call you on <strong data-ss-mobile-out></strong> within one working day (Monday to Saturday, 10 AM to 5:30 PM).</p>
                <p class="text-sm text-gray-500 mt-3 max-w-lg mx-auto">This is an enquiry, not the final admission. We will help you take admission on the UP SCVT portal (ITI code 2728) or for a management seat.</p>
                <div class="flex flex-wrap justify-center gap-3 mt-6">
                    <a data-ss-wa href="{wa_url()}" target="_blank" rel="noopener" class="inline-flex items-center gap-2 bg-green-700 hover:bg-green-600 text-white font-bold px-5 py-3 rounded-xl shadow">{wa_icon()}Also send on WhatsApp</a>
                    <a href="downloads.html" class="inline-flex items-center gap-2 bg-white text-blue-900 border-2 border-blue-200 hover:border-blue-400 font-bold px-5 py-2.5 rounded-xl">{ic("download", "w-5 h-5")}Download prospectus</a>
                </div>
            </div>
            <div data-ss-wa-panel class="hidden text-center py-4 md:py-8" hidden>
                <span class="mx-auto w-16 h-16 rounded-full bg-green-100 text-green-700 flex items-center justify-center mb-4">{wa_icon("w-8 h-8")}</span>
                <h2 data-ss-focus class="text-2xl md:text-3xl font-extrabold text-gray-900 outline-none">One last step: send it on WhatsApp</h2>
                <p lang="hi" class="text-lg font-bold text-blue-900 mt-1">आखिरी कदम: व्हाट्सऐप पर भेजें</p>
                <p class="text-gray-700 mt-4 max-w-lg mx-auto">WhatsApp opens with your details already typed. Press <strong>Send</strong> there and our admission team will call you on <strong data-ss-mobile-out></strong>.</p>
                <a data-ss-wa href="{wa_url()}" target="_blank" rel="noopener" class="mt-6 inline-flex items-center gap-2 bg-green-700 hover:bg-green-600 text-white font-extrabold text-lg px-7 py-4 rounded-xl shadow-lg">{wa_icon("w-6 h-6")}Send on WhatsApp</a>
                <p class="text-sm text-gray-500 mt-4">No WhatsApp? Call <a href="tel:+918840315353" class="font-bold text-blue-800">8840315353</a>.</p>
            </div>"""

    steps_html = "".join(f"""
                    <li class="flex gap-3"><span class="w-8 h-8 rounded-full bg-blue-900 text-white font-bold flex items-center justify-center flex-shrink-0">{n}</span>
                        <div><p class="font-bold text-gray-900">{t}</p><p class="text-sm text-gray-600">{d}</p></div></li>""" for n, t, d in (
        (1, "We call you", "Within one working day, Monday to Saturday, 10 AM to 5:30 PM."),
        (2, "Visit the campus", "See the workshops and labs and clear your doubts with our instructors."),
        (3, "Take admission", 'Online on the UP SCVT portal (ITI code 2728), or a management seat at the institute. <a href="fee.html" class="font-bold text-blue-800 underline">Admission &amp; fees</a>')))
    side = f"""
        <aside class="lg:col-span-4 space-y-5">
            <div class="reveal bg-white rounded-3xl shadow-xl p-6">
                <h2 class="text-xl font-extrabold text-gray-900 mb-4">What happens next</h2>
                <ol class="space-y-4">{steps_html}
                </ol>
            </div>
            <div class="reveal reveal-d1 bg-gradient-to-br from-blue-950 to-blue-800 text-white rounded-3xl shadow-xl p-6">
                <h2 class="text-xl font-extrabold">Prefer to talk?</h2>
                <p class="text-blue-100 text-sm mt-1">Call or WhatsApp the admission office. <span lang="hi">कॉल या व्हाट्सऐप करें।</span></p>
                <div class="grid gap-3 mt-4">
                    <a href="tel:+918840315353" class="inline-flex items-center justify-center gap-2 bg-white text-blue-900 font-bold px-5 py-3 rounded-xl hover:bg-blue-50 transition">{ic("phone", "w-5 h-5")}Call 8840315353</a>
                    <a href="{wa_url()}" target="_blank" rel="noopener" class="inline-flex items-center justify-center gap-2 bg-green-600 hover:bg-green-500 text-white font-bold px-5 py-3 rounded-xl transition">{wa_icon()}Chat on WhatsApp</a>
                </div>
            </div>
            <div class="reveal reveal-d2 bg-white rounded-3xl shadow-xl p-6">
                <h2 class="text-xl font-extrabold text-gray-900 mb-4">Keep these ready for admission</h2>
                <ul class="space-y-3 text-gray-700">{"".join(f'<li class="flex gap-3"><span class="mt-0.5 w-6 h-6 flex-shrink-0 rounded-full bg-green-100 text-green-700 flex items-center justify-center">{ic("check", "w-4 h-4")}</span><span>{x}</span></li>' for x in ("Aadhaar card", "Class 10 marksheet (class 8 for Sewing Technology)", "4 passport-size photos"))}</ul>
                <a href="downloads.html" class="inline-flex items-center gap-1 mt-4 font-bold text-blue-800 hover:text-red-600">Full checklist and prospectus {ic("arrow", "w-4 h-4")}</a>
            </div>
        </aside>"""

    main = f"""
<section class="relative z-10 -mt-20 md:-mt-28 container mx-auto px-4">
    <div class="grid lg:grid-cols-12 gap-6 lg:gap-8 items-start">
        <div class="lg:col-span-8 relative bg-white rounded-3xl shadow-2xl border-t-4 border-red-600 p-5 sm:p-8">
            <form data-ss-form="enquiry" novalidate>{fields}{done}
            </form>
            <noscript><p class="mt-4 rounded-2xl bg-amber-50 border border-amber-200 p-4 text-amber-900">This form needs JavaScript. Please call <a href="tel:+918840315353" class="font-bold">8840315353</a> or WhatsApp us.</p></noscript>
        </div>{side}
    </div>
</section>"""
    body = (top + main
            + section(heading("Questions", "About this form") + faq(ENQ_FAQ), narrow=True)
            + f'\n<script src="{FORMS_JS}" defer></script>')
    return page(site, "admission-enquiry.html", [HOME, CR_ADM, ("Enquiry form", None)], body,
                schema=[faq_schema(ENQ_FAQ)],
                title="Admission Enquiry Form 2027-28 | Subh Sneh ITI Kanpur",
                desc="Fill the Subh Sneh Private ITI admission enquiry form for 2027-28 in 2 minutes: Fitter, Electrician, Sewing Technology and COPA. Our team will call you back.")


# ====================================================================== build
# ====================================================================== legal pages (privacy policy, terms of use), linked from the footer
LEGAL_UPDATED = ("2026-12-05", "5 December 2026")
_A = 'class="text-blue-700 font-bold underline"'
PRIVACY = [
    ("p", "This policy explains what personal information Subh Sneh Private ITI (&ldquo;we&rdquo;) collects through subhsnehiti.com, why we collect it "
          "and what you can ask us to do with it. We follow India&rsquo;s Digital Personal Data Protection Act, 2023."),
    ("h2", "Who we are"),
    ("p", "Subh Sneh Private ITI, 126/28 S Block, Govind Nagar, Kanpur, Uttar Pradesh 208006. Email: subhsnehiti@gmail.com. Phone: 8840315353. "
          "For any question about your information, contact the principal at this address, email or phone number."),
    ("h2", "What we collect"),
    ("ul", [f'<strong>Admission enquiry and call-back forms</strong> (<a href="admission-enquiry.html" {_A}>admission enquiry</a> and the short form on our pages): '
            "name, mobile number, WhatsApp number, whether you are the student or a parent, the trade you are interested in, qualification, address and "
            "PIN code, the topics you ask about, your message and a good time to call.",
            "<strong>Calls, WhatsApp messages and emails</strong> you send us: whatever you choose to share.",
            "<strong>Fee-payment pages</strong>: some of these pages link to Google Forms where you send your payment details to us. Google Forms is run by Google.",
            "We do not ask for Aadhaar numbers, bank passwords, card details or OTPs on this website. Never share an OTP with anyone who calls in our name."]),
    ("h2", "Why we use it"),
    ("ul", ["To call you back or reply on WhatsApp about admission, trades, fees, scholarships and placement.",
            "To help you with the admission steps you ask about.",
            "We do not sell or rent your information, and we do not use it for anything unrelated to your enquiry."]),
    ("h2", "How the enquiry form sends your details"),
    ("p", "Depending on how the form is set up, it either opens WhatsApp with your details already typed (you choose whether to press Send, and the message "
          "is then handled by WhatsApp) or sends your details to a private Google Sheet that only our admission staff can open. "
          "If you do not tick the consent box, the form is not sent."),
    ("h2", "Who can see it"),
    ("ul", ["Our admission and office staff, only to answer your enquiry.",
            "Service providers that run the tools we use: Google (Google Sheets and Google Forms), WhatsApp (Meta) and Hostinger, which hosts this website.",
            "Government bodies, if the law requires it."]),
    ("h2", "How long we keep it"),
    ("p", "We keep enquiry details until the end of the admission session they relate to and for up to one more year, then delete them. If you take admission, "
          "your admission records are kept as the council and government rules require."),
    ("h2", "Cookies, ads and maps"),
    ("ul", ["Our own pages do not set tracking cookies.",
            'Some pages show Google AdSense ads. Google and its partners use cookies to show ads based on your visits to this and other websites. '
            f'You can turn off personalised ads in <a href="https://www.google.com/settings/ads" target="_blank" rel="noopener" {_A}>Google Ads Settings</a>. '
            f'See <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener" {_A}>how Google uses information from sites that use its services</a>.',
            "Our location maps are embedded from Google Maps, which may set its own cookies when the map loads.",
            "Like every website, our hosting server keeps short technical logs (IP address, browser and page requested) for security and to keep the site running."]),
    ("h2", "Students under 18"),
    ("p", "Many of our students are under 18. If you are under 18, please fill in the form together with a parent or guardian, or ask them to fill it in. "
          "The form has a &ldquo;Parent / guardian&rdquo; option for this."),
    ("h2", "Your rights"),
    ("ul", ["Ask what information we hold about you.",
            "Ask us to correct it, or to delete it.",
            "Withdraw your consent at any time: reply &ldquo;STOP&rdquo; on WhatsApp or call 8840315353, and we will stop contacting you.",
            "Complain to us first at subhsnehiti@gmail.com. We will reply as soon as possible, and within 30 days. You can also approach the Data Protection Board of India."]),
    ("h2", "Keeping it safe"),
    ("p", "This website uses HTTPS, and only the staff who need your details can open them."),
    ("h2", "Changes to this policy"),
    ("p", "If we change this policy, we will update this page and the date at the top."),
]
TERMS = [
    ("p", "These terms apply when you use subhsnehiti.com, the website of Subh Sneh Private ITI, Govind Nagar, Kanpur. By using the website you accept them."),
    ("h2", "Information on this website"),
    ("ul", ["We try to keep every page correct and up to date, but mistakes can happen.",
            "Fees, seats, admission dates, scholarships, exam dates and rules are set by NCVT/DGT, UP SCVT and the government, and they can change. "
            f'The official notices on <a href="https://www.scvtup.in/" target="_blank" rel="noopener" {_A}>scvtup.in</a> and '
            f'<a href="https://dgt.gov.in/" target="_blank" rel="noopener" {_A}>dgt.gov.in</a> are the final word.',
            "Please confirm important details with our office (8840315353) before you pay a fee or make a decision."]),
    ("h2", "An enquiry is not an admission"),
    ("p", "Sending an enquiry form does not book a seat. Admission happens through UP SCVT online counselling or a management seat at the institute, "
          "after document checks and payment of the fee."),
    ("h2", "Fees and payments"),
    ("ul", ["Pay only by the methods shown on our official fee pages or at the institute office, and keep your receipt.",
            "We will never ask for your OTP, UPI PIN or bank password.",
            "Refunds, if any, follow the rules of the council and the institute. Ask the office before you pay."]),
    ("h2", "Placement"),
    ("p", "We help trainees with campus interviews, job fairs and apprenticeships. Selection depends on the employer and on the trainee, so a job is not guaranteed. "
          "Past placement figures do not promise future results."),
    ("h2", "Using our content"),
    ("ul", ["The text, photos and logo on this website belong to Subh Sneh Private ITI. Do not copy them for commercial use without our written permission.",
            "You may quote short facts with a link to the page they come from.",
            "Names such as NCVT, SCVT, DGT and the company names in our placement section belong to their owners and are used only to give information."]),
    ("h2", "Fair use of the website"),
    ("p", "Do not send false or spam enquiries, try to break into the website or use it for anything illegal."),
    ("h2", "Links to other websites"),
    ("p", "We link to government portals and other useful websites. We are not responsible for their content or for how they handle your information."),
    ("h2", "Liability"),
    ("p", "The website is provided as it is. As far as the law allows, we are not responsible for loss caused by relying on information on the website "
          "without confirming it with our office."),
    ("h2", "Privacy"),
    ("p", f'How we handle your information is explained in our <a href="privacy.html" {_A}>privacy policy</a>.'),
    ("h2", "Law and contact"),
    ("p", "These terms follow the laws of India, and the courts at Kanpur, Uttar Pradesh have jurisdiction. "
          "Questions: subhsnehiti@gmail.com or 8840315353, Monday to Saturday, 10:00 AM to 5:30 PM."),
]


def legal_blocks(blocks):
    out = []
    for kind, val in blocks:
        if kind == "h2":
            out.append(f'<h2 class="text-2xl md:text-3xl font-extrabold text-gray-900 mt-10 mb-4">{val}</h2>')
        elif kind == "p":
            out.append(f'<p class="text-lg text-gray-700 leading-relaxed mb-4">{val}</p>')
        elif kind == "ul":
            out.append('<ul class="list-disc pl-6 space-y-2 text-lg text-gray-700 leading-relaxed mb-4 marker:text-blue-700">'
                       + "".join(f"<li>{li}</li>" for li in val) + "</ul>")
    return "".join(out)


def legal_page(rel_path, name, title, desc, lead, blocks):
    body = (hero(name, [HOME], "Subh Sneh Private ITI", name, lead)
            + section('<article class="max-w-3xl mx-auto">'
                      + f'<p class="text-sm font-semibold text-gray-500 mb-6">Last updated: <time datetime="{LEGAL_UPDATED[0]}">{LEGAL_UPDATED[1]}</time></p>'
                      + legal_blocks(blocks) + "</article>", bg="white"))
    schema = [{"@context": "https://schema.org", "@type": "WebPage", "name": name, "url": BASE + rel_path, "inLanguage": "en",
               "dateModified": LEGAL_UPDATED[0], "publisher": {"@id": ORG_ID}}]
    return page(site, rel_path, [HOME, (name, None)], body, title=title, desc=desc, schema=schema)


def privacy_page():
    return legal_page("privacy.html", "Privacy policy", "Privacy Policy | Subh Sneh Private ITI, Kanpur",
                      "How Subh Sneh Private ITI, Kanpur collects, uses and protects the details you send through the admission enquiry form, and your rights.",
                      "What we collect through this website, why, who can see it and how to ask us to correct or delete it.", PRIVACY)


def terms_page():
    return legal_page("terms.html", "Terms of use", "Terms of Use | Subh Sneh Private ITI, Kanpur",
                      "Terms for using subhsnehiti.com, the website of Subh Sneh Private ITI, Kanpur: information accuracy, enquiries, fees, placement and content use.",
                      "The rules for using subhsnehiti.com, in plain language.", TERMS)


if __name__ == "__main__":
    for rel_path, t in HT.items():
        write(rel_path, hindi_trade(rel_path, t))
    for a in ARTICLES:
        write(a[0], article_page(a))
    write("career-guide.html", guide_hub())
    write("downloads.html", downloads_page())
    write("results.html", results_page())
    for p in PAYMENTS:
        write(p["rel"], pay_page(p))
    write("about.html", about_page())
    write("admission-enquiry.html", enquiry_page())
    write("404.html", not_found_page())
    write("privacy.html", privacy_page())
    write("terms.html", terms_page())
    # sitemap.xml is written by _src/make_sitemap.py (run it last)
