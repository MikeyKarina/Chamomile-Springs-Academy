# Chamomile Springs Academy Kakamega

## Run the website

Open **dist/index.html** directly or serve the contents of **dist** with any static host. The six HTML pages use relative links. Keep **assets**, **style.css** and **main.js** beside the pages. No Node packages, build service, tracking script or external fonts are required. To preview locally with Python, run `python3 -m http.server 8080 --directory dist` and open http://localhost:8080/.

## Edit the site

* Edit the HTML files directly, or edit the common templates and page content in **build.py** and run `python3 build.py`. This regenerates all six HTML files and overwrites direct HTML edits. CSS, JavaScript and assets are independent.
* The 2026 announcement invites enquiries without promising availability. Confirm current admissions information before a public launch. The school should approve or replace the two suggestions on About Us.
* **assets/crest.webp** is the original supplied school crest. The palette follows the supplied colours. The other seven WebP images are illustrative AI-generated scenes. To use approved school photos, replace the corresponding files, update the alternative text and revise the image notices. Use a wide hero with the focal point on the right and 3:2 activity photos.
* The map uses Township Primary as the landmark. Replace the maps address with a school-confirmed pin if available. Test the school email, website address, WhatsApp number and telephone on a real device before launch.

## Enquiries

The default static configuration validates in the browser and prepares an unsent message addressed to info@chamomileacademy.co.ke. The parent has to select **Open Email App** and send it. The manual copy option supports webmail and devices without a configured mail app. No form entries are saved to a database or local storage. WhatsApp starts with a generic enquiry and never includes form fields automatically.

### Optional direct delivery

1. Set up an HTTPS server endpoint on your domain. Keep credentials and the recipient address on the server. Add rate limiting, request size limits and server-side field validation. Review access, consent and retention for children's information with the school. Do not put form contents in logs, analytics or URLs.
2. Accept a JSON POST with a **kind** of **admissions** or **contact** and the fields **name**, **telephone**, **email** and **message**. Admissions also includes **child** and **programme**, using the full programme name. Require name and email for both. Require telephone, child and programme for admissions and message for contact. Reject unrecognised programmes. Use a verified sender and a validated reply address.
3. Return a 2xx response containing `{"ok":true}` only after the server accepts the enquiry for delivery. Use an appropriate error status for failures.
4. In **dist/main.js** set **enquiryEndpoint** to the same-origin route, for example `'/api/enquiries'`. The client updates the button, prevents repeat clicks while pending and offers a draft if receipt cannot be confirmed within 15 seconds.
5. With fictional details, test both forms, inbox receipt, invalid input, server errors and timeouts before making the site public. Clear the endpoint value to restore email draft mode.

DM Sans and Fraunces are bundled as local font subsets under their included OFL licences.
