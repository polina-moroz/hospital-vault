# 2026-12-09 Client UX Design

Recording: [Fathom](https://fathom.video/calls/930502355)

Client call. Roles: client (product owner side, two people), client's new technical advisors (two people, external, contact the client only), PM, BA, tech lead. Topic: agree the MVP feature list.

## Action items

| Who | What | When |
|---|---|---|
| BA | Feature list: launch in Texas and Ontario; Canada clinics only; search suggestions to Phase 2; clinic plans without limits | today |
| BA | Requirements: launch region, Canada clinics only, suggestions to Phase 2, clinic care team on any plan (PR with a diff table) | after the feature list |
| PM | Send the agreed feature list to the client | after the update |
| PM + tech lead | Estimate the facilitator portal (leads, statistics, billing) so the client can decide whether to take it earlier | open |
| PM | Request edit access to the design agency's Figma once the file is moved to the agency's corporate Figma | when the file is moved |
| Frontend | Check the design site link and password the client sent in Slack | today |
| All | Detail questions via Slack; next client call on Monday | Monday |

## Decisions and facts

**Launch and data:**
- Launch region: Texas and Ontario. English only. The whole US and Canada come after launch.
- No new scraping for launch. Data already collected is matched to the public databases and cleaned; only matched profiles are shown. Matching covers Texas and Ontario only.
- Canada: only collected clinics are shown, no collected doctors. Canadian doctors can sign up themselves.
- US: collected doctors and clinics.
- Collected reviews: shown as a paraphrased summary, never copied text, with an average rating out of 5 from ZocDoc, Healthgrades and WebMD.
- Patients can leave reviews on doctor and clinic pages.

**Search:**
- No radius. The city comes from the IP address; the patient can choose another city.
- Search suggestions while typing: Phase 2 (not crucial for the client; slow on the current database).
- Search by doctor name or clinic name. Classic and AI search.
- Insurance filter for US locations only.
- Search order as the client sent earlier: doctors first; clinics first for med spa, dental, physio and optometry; a name search leads to that doctor or clinic.
- Phase 2: SEO pages and footer cross-links, related specialties on empty results, ranking formula.

**Home:** six fixed specialty categories. Phase 2: voice input, categories by popularity.

**Plans:**
- Doctor, claimed and free: appointment requests only. Paid: online booking and a higher place in search.
- Unclaimed doctor or clinic: requests go to the admin panel.
- Clinic, claimed and free: appointment requests and links doctors to itself for free. Paid: a higher place in search. No limits on the number of doctors in the MVP; tiers later.
- Doctors collected with a clinic stay shown when the clinic claims its profile, paid or not.
- A clinic adds a doctor without the doctor's consent; the doctor's right to decline is Phase 2.
- Doctor and clinic remove nothing themselves; they request an edit.
- Phase 2: clinic gallery (before and after pictures).

**Booking:** guest booking, appointment request when booking is not available, terms and privacy consent, confirmation and reminder emails in the new design, cancel, reschedule.

**AI assistant:**
- MVP: side panel and chat page, doctor suggestions, booking and requests from the chat, answer guardrails, chat history, answer quality tuned with the client's testing.
- Phase 2: Care Journeys, compliance labels and flagging, step status and share buttons.

**Sign-in and providers:**
- Phase 2: license verification, switching between personal and provider accounts.
- Provider landing and plans, dashboards for doctors and clinics. Phase 2: Growth Partner, pay per lead.

**Global Care:**
- MVP: landing pages (about five) and the inquiry form; the form goes to the client's admin panel.
- Phase 2: facilitator portal (leads, statistics, billing), partners, connection to the chat.

**Admin:**
- Leads and requests; plan prices, legal and page texts; raw data download.
- Phase 2: custom analytics.

**Security:** the Sigma report items are in the MVP.

## Notes

- The launch region changed again on this call (earlier: whole US and Canada without Quebec). The client's technical advisors and the tech lead backed starting small.
- The design agency moves the Figma file to its corporate Figma; the team has to request edit access there.
