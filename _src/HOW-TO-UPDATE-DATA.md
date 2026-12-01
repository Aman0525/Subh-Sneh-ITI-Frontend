# How to update the website data (no coding needed)

The website reads six spreadsheet files from the `data` folder on the server.
When you replace one of these files, the website shows the new information straight away. No rebuild is needed.

| File | What goes in it | Where it appears on the website |
|---|---|---|
| `data/placements.csv` | Placed trainees | Placement record page (`placement-record.html`) and the chart on the Campus placement page |
| `data/faculty.csv` | Instructors | Faculty page, "Meet our instructors" |
| `data/success-stories.csv` | Trainee success stories | Homepage, "Student Success Stories" |
| `data/reviews.csv` | Reviews from students and parents | Reviews page, "What our students and parents say" |
| `data/notices.csv` | Notices (admission, exams, results, events) | Homepage, "Notice board" (newest 6 are shown) |
| `data/toppers.csv` | Toppers of each batch | Exams & results page (`results.html`), "Our toppers" |

While a file has no rows, its section stays hidden, so the website never shows an empty box. (The notice board instead shows "No new notices right now".)

## Step by step

1. Get the file: Hostinger, then **File Manager**, then `public_html` and the `data` folder, then **Download**.
2. Open it in Excel (or Google Sheets).
3. Keep the first row (the column names) exactly as it is. Add one row per person.
4. Save it as **CSV UTF-8 (Comma delimited) (.csv)** with the same file name.
   In Google Sheets: **File, Download, Comma-separated values (.csv)**, then rename it to the same file name.
5. Upload it to `public_html/data/` in File Manager and choose **Replace**.
6. Open the page and refresh it. If you still see the old version, flush the Hostinger CDN cache once.

## The columns

### placements.csv

| Column | Example | Notes |
|---|---|---|
| year | 2025 | Year the trainee was placed |
| name | Ramesh Kumar | Full name (the institute has permission) |
| trade | Fitter | Fitter, Electrician, Sewing Technology or COPA |
| company | Tata Motors | Company name |
| city | Pune | City of the job |
| type | Job | Job or Apprenticeship |

### faculty.csv

| Column | Example | Notes |
|---|---|---|
| name | Ramesh Kumar | |
| designation | Group Instructor | Principal, Group Instructor, Instructor, Placement Officer... |
| trade | Fitter | Trade they teach |
| qualification | ITI Fitter, CITS (NCVT) | Degrees, diplomas, CITS |
| experience | 12 | Number of years (shown as "12 years of experience") |
| photo | ramesh-kumar.jpg | File name of the photo in `image/faculty/` |

### success-stories.csv

| Column | Example | Notes |
|---|---|---|
| name | Pooja Verma | |
| trade | Sewing Technology | |
| year | 2025 | Year of passing or placement |
| company | Shahi Exports | Where they work |
| quote | The practical training helped me get my first job. | One or two sentences in the trainee's own words |
| photo | pooja-verma.jpg | File name of the photo in `image/students/` |

### reviews.csv

| Column | Example | Notes |
|---|---|---|
| name | Amit | First name is enough |
| rating | 5 | 1 to 5 |
| review | Good teachers and regular practicals. | Copy the review word for word |
| source | Google | Google, Justdial, Sulekha, Parent... |
| date | Jan 2026 | |

Only add real reviews and real trainees, from people who agreed to be shown. Google can penalise invented reviews.

### notices.csv

| Column | Example | Notes |
|---|---|---|
| date | 2027-06-01 | Write it as YEAR-MONTH-DAY. Notices from the last 30 days get a red "New" badge |
| title | Admission 2027-28 has started | Short headline |
| details | Forms are available at the office from 10 AM to 5:30 PM. | One or two sentences |
| link | fee.html | Optional: a page on this website (like `fee.html`) or a full web address starting with https:// |
| tag | Admission | Admission, Exam, Result, Scholarship, Placement or Event (each has its own colour) |

### toppers.csv

| Column | Example | Notes |
|---|---|---|
| year | 2026 | Batch year |
| name | Ramesh Kumar | Full name (only with the trainee's permission) |
| trade | Fitter | Fitter, Electrician, Sewing Technology or COPA |
| percentage | 86.5 | Just the number; the % sign is added |
| rank | 1 | 1, 2 and 3 get gold, silver and bronze badges |
| photo | ramesh-kumar.jpg | File name of the photo in `image/students/` (optional) |

## Photos

- Instructors: upload to `public_html/image/faculty/`. Trainees: upload to `public_html/image/students/`. Create the folder once if it is missing.
- Square photos about 400 x 400 pixels, JPG or WEBP, under 150 KB each.
- Use simple file names without spaces, for example `ramesh-kumar.jpg`, and type the same name in the `photo` column.
- No photo? Leave the column empty: the website shows the person's initials instead.

## Tips

- Commas inside a value are fine (Excel adds quotes automatically).
- Do not leave empty rows in the middle of the sheet.
- Spell trade names the same way every time.
- To remove someone, delete their row and upload the file again.
- Every few months, ask the developer to rebuild the site: it also writes the data into the page HTML, which helps Google.
