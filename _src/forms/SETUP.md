# Admission enquiry form: connect the Google Sheet

The website's **admission enquiry form** (`admission-enquiry.html`) and the homepage **Request a callback** form save every enquiry as a new row in a Google Sheet. Each enquiry also sends an email to the institute, and the student sees an enquiry number such as **SS-1001**.

Until the Sheet is connected, both forms still work. They open WhatsApp with the student's details already typed, so no enquiry is lost.

Do the setup once. It takes about 5 minutes.

## 1. Create the Sheet and add the script

1. Sign in to the Google account that should own the enquiries. The institute's account (subhsnehiti@gmail.com) is best, because the emails go to the account that owns the Sheet.
2. Open **sheets.new** to create a new Sheet. Name it *Subh Sneh ITI - Admission enquiries*.
3. In the Sheet, open **Extensions > Apps Script**.
4. Delete the sample code. Paste everything from `_src/forms/apps-script/Code.gs`, then click **Save**.
5. Optional: to email more people (for example a counsellor), put their addresses in `EXTRA_EMAILS` at the top, separated by commas, and save.

## 2. Allow the permissions

1. In the function list next to **Run**, choose `setup`, then click **Run**.
2. Click **Review permissions** and choose the same Google account.
3. Google shows *"Google hasn't verified this app"*, because this is your own private script. Click **Advanced**, then **Go to … (unsafe)**, then **Allow**.
4. Go back to the Sheet. A tab called **Enquiries** now has the column headings.

Optional check: choose `testEnquiry` and click **Run**. A row for *Test Student* appears and you get an email. Delete that row afterwards.

## 3. Publish the script as a web app

1. Click **Deploy > New deployment**.
2. Click the gear icon and choose **Web app**.
3. Fill in:
   - **Description:** Website forms
   - **Execute as:** Me
   - **Who has access:** Anyone (not "Anyone with a Google account")
4. Click **Deploy**, then copy the **Web app URL**. It ends with `/exec`.

## 4. Put the URL on the website

1. Open `all/forms.js` and find this line near the top:
   ```
   var ENDPOINT = '';
   ```
2. Paste the URL between the quotes:
   ```
   var ENDPOINT = 'https://script.google.com/macros/s/XXXXXXXX/exec';
   ```
3. Upload `all/forms.js` to Hostinger in `public_html/all/`, replacing the old file. Then flush the Hostinger CDN cache.
4. Open https://subhsnehiti.com/admission-enquiry.html and send a test enquiry. You should see an enquiry number, a new row in the Sheet and an email.

## Daily use

- **Rows:** the newest enquiry is at the bottom. New ones show **New** in yellow in the **Status** column.
- **After calling:** set the Status from the drop-down (Called, Interested, Visited campus, Admitted, Not interested, Wrong number). Write anything useful in **Staff notes**.
- **Repeat of:** if the same mobile number enquires again within 30 days, this column shows the earlier enquiry number.
- **Check (possible spam):** marks a form that was filled in under 1.5 seconds. Call it if it looks real, otherwise delete it.
- **Counsellors:** share the Sheet with them (**Share**, as Editor). The **Google Sheets** phone app works well for calling straight from the list.
- **Email buttons:** each email has **Call** and **Reply on WhatsApp** buttons.

## Changing the script later

After editing the code in Apps Script, go to **Deploy > Manage deployments**, click the pencil icon, set **Version** to **New version** and click **Deploy**. The URL stays the same.

Do not use **New deployment** for an update. That creates a different URL, and the website would keep sending to the old one.

## Limits and privacy

- **Email limit:** a free Gmail account can send about 100 emails a day from a script. If the limit is reached, enquiries are still saved in the Sheet; only the email is skipped.
- **Data collected:** the form asks only what the admission team needs to call back. It does not ask for Aadhaar or marks.
- **Access:** keep the Sheet shared only with staff who need it.
- **Old enquiries:** delete them after each admission season, or move them to a separate file kept for a year at most.

## If something goes wrong

- **The form says "could not be sent":**
  - Check that the deployment is set to **Anyone**.
  - Check that the URL in `all/forms.js` ends with `/exec`, not `/dev`.
  - In Apps Script, look under **Executions** for errors.
- **Your changes to the script are not working:** deploy a **new version** as described in "Changing the script later".
- **To pause the Sheet:** set `ENDPOINT` back to `''` and upload `all/forms.js`. The forms go back to WhatsApp mode.
- **Adding or renaming a choice** (a trade, a class, a topic): change it in the website (`enquiry_page()` in `_src/build_extra.py`, and the callback form in `index.html`) and in `ALLOWED` in `Code.gs`. The script ignores any value that is not in its list.
