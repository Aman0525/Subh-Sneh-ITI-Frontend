# SEO and promotion kit: Subh Sneh Private ITI

Prepared 30 November 2026. Everything on the website itself is done (see "What the website already does" at the end).
The steps below happen outside the website and need your Google, Hostinger and directory logins.

---

## 1. Do these first (this week, about 1 hour)

### 1.1 Upload the latest website
Use `subhsnehiti-upload-2026-11-30-v2.zip` (next to the site folder). It adds:

- `about.html` and `404.html`
- `llms.txt`
- the IndexNow key file `4bc78ee73cb1e3730411447d1a05086d.txt`
- `image/og/` and `image/hero/`

It also updates every page, `sitemap.xml` and `.htaccess`. Upload it the same way as last time, then flush the CDN cache.

### 1.2 Google Search Console (most important)
1. Open https://search.google.com/search-console and click **Add property**, then **Domain**, and type `subhsnehiti.com`.
2. Google shows a TXT record. In Hostinger hPanel, go to **Domains**, choose subhsnehiti.com, then **DNS / Nameservers**, and click **Add record**: Type **TXT**, Name **@**, and paste the value. Back in Search Console, click **Verify**. It can take from a few minutes to a few hours.
3. Open **Sitemaps** and submit `https://subhsnehiti.com/sitemap.xml`.
4. Open **URL inspection**, type `https://subhsnehiti.com/` and click **Test live URL**. "URL is available to Google" confirms that Googlebot gets through the Hostinger CDN. Then click **Request indexing**.
5. Request indexing for these pages too (a few per day is fine):
   - https://subhsnehiti.com/about.html
   - https://subhsnehiti.com/fitter.html
   - https://subhsnehiti.com/electrician.html
   - https://subhsnehiti.com/sewing.html
   - https://subhsnehiti.com/fee.html
   - https://subhsnehiti.com/best-private-iti-kanpur.html
   - https://subhsnehiti.com/hindi.html
   - https://subhsnehiti.com/contact.html
   - https://subhsnehiti.com/ins_placement.html
6. Check **Pages** (indexing) once a week. The goal is that all 46 pages in the sitemap show as indexed.

### 1.3 Bing Webmaster Tools (this is also how ChatGPT search and Copilot find you)
1. Open https://www.bing.com/webmasters and choose **Import from Google Search Console**. It copies the site and sitemap in one step.
2. Open **URL Inspection**, type the homepage and check **Live URL**.
3. Tell Claude "uploaded", and the new pages will be sent to Bing through IndexNow. (Or run `python3 -I _src/indexnow.py . --all` yourself.)

### 1.4 Check two Hostinger settings
- **CDN security:** hPanel, then **Websites**, then **Manage**, then **Performance**, then **CDN**, then **Manage**, then the **Security** tab.
  - The security level should be **Medium** or **Low**.
  - **Under Attack mode** should be off.
  - **Traffic blocking** should not block any country, especially the United States, where Googlebot crawls from.
  - No search engine bot should be blocked.
- **AI crawlers:** hPanel, then **Analytics**, then the **AI traffic** card, then the **AI crawlers** tab, then **Manage crawlers**. Make sure **Block** is off for **GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, PerplexityBot** and the others.
  - In our test on 30 Nov, GPTBot (OpenAI) received "429 Too many requests" while the other AI bots were allowed. This setting is the likely reason.

---

## 2. Google Business Profile (the biggest lever for "ITI near me" and "best ITI in Kanpur")

The map results ("local pack") are decided mostly by the Business Profile: complete details, real photos, reviews and regular posts.

**Name.** Google's rules say the name must be the real-world name (for example "Subh Sneh Private ITI"). Words like "Best Private iti in Kanpur" in the name break the rules, and profiles can be suspended for it. Your decision; just keep it in mind.

**Categories.** Pick the closest ones Google offers:
- **Primary:** "Vocational school" (or "Technical school")
- **Additional:** "Technical school", "Training centre", "Educational institution"

**Description** (paste as is, 672 of 750 characters):

> Subh Sneh Private ITI is a private Industrial Training Institute in Govind Nagar, Kanpur, running since 2012. We offer the NCVT-approved Fitter and Electrician trades (2 years, for class 10 pass students) and Sewing Technology (1 year, for class 8 pass students); COPA is available through a partner ITI. All trades are open to girls and boys. Training combines theory with hands-on workshop practice, and our placement cell organises campus interviews, job fairs and apprenticeships. Students can apply for the UP Government scholarship. Admission 2027-28: June to 28 August 2027 (UP SCVT ITI code 2728). Near Nandlal Chauraha, about 1 km from Govindpuri railway station.

Hindi version, for posts, Facebook or WhatsApp Business:

> शुभ स्नेह प्राइवेट आईटीआई, गोविंद नगर, कानपुर में 2012 से चल रहा मान्यता प्राप्त प्राइवेट आईटीआई है। यहाँ 10वीं पास छात्रों के लिए NCVT मान्यता प्राप्त फिटर और इलेक्ट्रीशियन (2 वर्ष) और 8वीं पास छात्रों के लिए सीविंग टेक्नोलॉजी (1 वर्ष) ट्रेड हैं; कोपा सहयोगी आईटीआई के माध्यम से। सभी ट्रेड लड़कियों और लड़कों दोनों के लिए खुले हैं। वर्कशॉप में प्रैक्टिकल ट्रेनिंग, प्लेसमेंट सेल, जॉब फेयर, अप्रेंटिसशिप और उत्तर प्रदेश सरकार की छात्रवृत्ति में सहायता। एडमिशन 2027-28: जून से 28 अगस्त 2027 (SCVT आईटीआई कोड 2728)। नंदलाल चौराहे के पास, गोविंदपुरी स्टेशन से लगभग 1 किमी।

**Services** (add each, with a short line):
- ITI Fitter course: 2 years, class 10 pass with Science, 60 seats
- ITI Electrician course: 2 years, class 10 pass with Science, 40 seats
- Sewing Technology course: 1 year, class 8 pass, 40 seats
- COPA computer course: 1 year, class 10 pass, through a partner ITI
- ITI admission help: UP SCVT online admission (ITI code 2728) and management seats
- Placement and apprenticeship support
- UP Government scholarship help

**Other fields:**
- **Website:** https://subhsnehiti.com/
- **Appointment link:** https://subhsnehiti.com/fee.html
- **Phone:** 8840315353
- **Hours:** Monday to Saturday 10:00 to 17:30; Sunday closed. Add special hours for holidays.

**Photos.** Add 20 to 30 real photos now, then 2 or 3 new ones every month:
- the building and signboard
- the Fitter workshop, electrical lab, sewing lab and computer lab
- classrooms, the library, job fairs and events
- the logo and a cover photo

The website's real photos are in `image/tour/`, `image/home/` and `Gallery/`.

**Posts (Updates).** Post weekly from May to August, and monthly otherwise. Three ready posts:
1. *Admission 2027-28 is open:* "Admission for ITI Fitter, Electrician and Sewing Technology at Subh Sneh Private ITI, Govind Nagar, Kanpur is open from June to 28 August 2027. Girls and boys can apply. Call 8840315353 or visit us, Mon–Sat 10 AM–5:30 PM." Button: **Learn more**, linking to https://subhsnehiti.com/fee.html
2. *Placement:* "More than 20 companies came to our Mega Job Fair 2026 for on-the-spot interviews. Our placement cell helps every trainee with jobs and apprenticeships." Button: **Learn more**, linking to https://subhsnehiti.com/ins_placement.html
3. *Scholarship:* "UP Government scholarship registration usually opens around 1 July. Keep your income certificate, caste certificate, Aadhaar and bank details ready. We help every student apply." Button: **Learn more**, linking to https://subhsnehiti.com/gov_scholarship.html

**Reviews.** These are the strongest local ranking signal, and AI answers read them too.
- Ask every passing-out batch and parents. Use the QR poster (`_src/print/review-qr-poster.pdf`) and this WhatsApp message:
  - English: "Thank you for training with us at Subh Sneh ITI. If you are happy with your experience, please share an honest review on Google: https://share.google/NVycg4B0Rysc1iuSf"
  - Hindi: "शुभ स्नेह आईटीआई के साथ जुड़ने के लिए धन्यवाद। अगर आपका अनुभव अच्छा रहा है, तो कृपया Google पर अपना सच्चा रिव्यू लिखें: https://share.google/NVycg4B0Rysc1iuSf"
- Reply politely to every review within a week, including negative ones.
- Never offer gifts or discounts for reviews, and never post reviews yourself. Google removes them and can penalise the profile.

---

## 3. Directories and citations (use exactly the same details everywhere)

Copy this block exactly:

```
Subh Sneh Private ITI
126/28 S Block, Govind Nagar, Kanpur, Uttar Pradesh 208006 (near Nandlal Chauraha)
Phone: +91 8840315353 | WhatsApp: +91 6388880489 | Email: subhsnehiti@gmail.com
Website: https://subhsnehiti.com/
Hours: Monday to Saturday, 10:00 AM to 5:30 PM
```

**Short description** (133 characters): Private ITI in Govind Nagar, Kanpur since 2012: NCVT Fitter and Electrician, Sewing Technology, placement support and UP scholarship.

| Priority | Where | What to do |
|---|---|---|
| 1 | Justdial (listing exists) | Claim or verify it; correct the name, add the website, trades, hours and photos |
| 1 | Sulekha (listing exists) | Same as Justdial |
| 1 | Official listings: NCVT MIS / Skill India Digital ITI search, UP SCVT / URISE (https://urise.up.gov.in/iti/2728) | Check that the name, address, phone and trades are right. Google and AI tools trust these official pages most. Ask SCVT to correct anything wrong. |
| 2 | Bing Places (https://www.bingplaces.com) | Import from Google Business Profile in one click |
| 2 | Apple Business Connect (https://businessconnect.apple.com) | Shows the ITI on Apple Maps for iPhone users |
| 2 | Shiksha, Collegedunia, CollegeDekho, Careers360 | Use their "add / claim your institute" option. Their "ITI colleges in Kanpur" lists rank for "top 10 ITI in Kanpur" searches. |
| 3 | Facebook page, Instagram, YouTube channel, LinkedIn page | Use the same name and details. Short workshop videos on YouTube are often quoted by AI answers. |

When the profiles exist, send the links to Claude so they can be added to the website's structured data (`sameAs`). That connects all the profiles to the website for Google and AI.

---

## 4. AI search: ChatGPT, Google AI Overviews and Gemini, Perplexity, Copilot

These tools search the web, then answer from pages that state facts clearly and that other sites confirm.
- ChatGPT search and Copilot use Bing's index.
- Gemini and AI Overviews use Google's index.
- Perplexity uses its own crawler and others.

**Already done on the website:**
- the About / key facts page
- `llms.txt`
- structured data (organisation, courses, FAQs, articles)
- Hindi pages
- IndexNow for Bing
- the AI crawlers are allowed in `robots.txt`

**What helps from your side:**
- Keep the facts identical everywhere: name, address, phone, trades, seats and admission dates.
- Get listed on the education portals and keep Justdial and Sulekha correct.
- Collect genuine Google reviews.
- Post updates and photos regularly.

**Monthly check (5 minutes).** Ask ChatGPT (with search on), Perplexity and Google these questions:
- "best private ITI in Govind Nagar Kanpur"
- "Subh Sneh ITI Kanpur"
- "ITI Fitter admission Kanpur 2027"

Note whether Subh Sneh appears and which sites are cited. If an answer is wrong, fix the information on the site it cites.

---

## 5. Keep the website fresh (Google and AI prefer active sites)

- **Every month:** update the notice board (`data/notices.csv`) and send one event with photos to add.
- **May to August:** weekly Google posts, plus WhatsApp status with the prospectus link (https://subhsnehiti.com/downloads.html).
- **After results:** add toppers (`data/toppers.csv`), real success stories with consent (`data/success-stories.csv`) and the year-wise placement list (`data/placements.csv`). Once the placement list has rows, ask for a rebuild so that page becomes visible to Google.
- **Short videos:** 30–60 second workshop clips on YouTube Shorts and Instagram, with titles such as "ITI Fitter workshop, Subh Sneh ITI Kanpur".

---

## 6. Which page targets which search

| Search people type | Page |
|---|---|
| Subh Sneh ITI / Subh Sneh Private ITI Kanpur | Homepage, About |
| best private ITI in Kanpur, top 10 private ITI in Kanpur | best-private-iti-kanpur.html, homepage (and the list sites in section 3) |
| best government ITI in Kanpur | government-vs-private-iti-kanpur.html |
| ITI in Govind Nagar, private ITI Govind Nagar | Homepage, contact.html, Google Business Profile |
| best ITI for Fitter / Electrician in Kanpur | fitter.html, electrician.html |
| sewing technology ITI Kanpur | sewing.html |
| ITI admission Kanpur 2027 | fee.html, downloads.html |
| ITI with best placement in Kanpur | ins_placement.html, placement-record.html (once it has data) |
| कानपुर में सबसे अच्छा प्राइवेट आईटीआई | hindi.html and the Hindi trade pages |
| Subh Sneh Private ITI Kanpur reviews | reviews.html and the Google reviews |
| ITI ke baad kya kare, apprenticeship, ITI vs polytechnic, government jobs after ITI | the career guides (English and Hindi) |

---

## 7. What to measure

- **Search Console:** clicks and impressions for the searches above, and the number of indexed pages.
- **Business Profile performance:** calls, direction requests and website clicks.
- **Optional:** create a Google Analytics 4 property and send Claude the Measurement ID (G-...) to add it to every page.

## 8. Realistic timeline

| Searches | When to expect results |
|---|---|
| Brand searches ("Subh Sneh ITI") | Usually within days to a few weeks of Search Console submission |
| "ITI in Govind Nagar", Kanpur map results | Mostly the Business Profile; 1–3 months with reviews and posts |
| "best / top 10 private ITI in Kanpur" | List sites dominate; listings plus reviews; 3–6 months |
| Career guide searches (national, competitive) | Gradual traffic over 3–12 months |

---

## What Claude needs from you

1. **GPS location:** in Google Maps, right-click the ITI pin and copy the numbers (for example 26.4xx, 80.3xx). This makes the address more precise for map searches.
2. **NCVT MIS ITI code:** from the affiliation certificate. A strong trust signal.
3. **Facebook, Instagram, YouTube and LinkedIn links**, once they exist.
4. **Google Analytics 4 Measurement ID**, if you want visitor statistics.
5. **1st-year exam fee:** please confirm whether it is ₹1,715 (page text) or ₹1750 (QR image).
6. **Apprentice stipend:** confirm the ₹12,000–18,000 figure on the trade pages; the government minimum is ₹6,800–12,300.
7. **Real photos of the library and the computer lab.**

## What the website already does (30 Nov 2026)

- **Pages and tags:**
  - one H1, a unique title and a unique description on every page
  - self-canonical URLs on one address (non-www, https)
  - hreflang pairs for the Hindi pages
- **Sitemap:** 46 pages with accurate dates, written by `_src/make_sitemap.py`.
- **robots.txt:** allows all crawlers.
- **Hidden from search:** the payment pages, the empty placement record and the 404 page.
- **Structured data:**
  - Organisation (EducationalOrganization and LocalBusiness), with SCVT code, contact points, hours, map, trades and profiles
  - WebSite (for Google's site name)
  - Course on the six trade pages, and FAQ on 24 pages
  - Article on the 8 guides, and AboutPage
  - Breadcrumbs everywhere
- **Sharing tags:** per-page preview photos (JPEG for WhatsApp), `og:locale` and large-image previews.
- **New pages:** the About / key facts page and a friendly 404 page.
- **AI and Bing:** `llms.txt` for AI crawlers, and an IndexNow key for instant Bing updates.
- **Speed:** a smaller hero image for phones. Lighthouse gives 97–100 performance and 100 accessibility, best practices and SEO on the pages tested.
