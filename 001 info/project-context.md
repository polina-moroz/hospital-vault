# hospital.com: project context

Working reference for the BA. Roles only, no people names.

## Links

| What | Link |
|------|------|
| WBS v2 (main, kept by PM) | https://docs.google.com/spreadsheets/d/1QGF-yCZumH0yCCwqh17mR2_B7w0oj971lUIzvVw905I/edit |
| WBS v2 (BA copy) | https://docs.google.com/spreadsheets/d/1PU08PMri7n93nW7HMCxz_jewIa85YvhUI6-qyJgzwQQ/edit |
| Remediation plan for the design contractor's security report (by tech lead) | https://drive.google.com/open?id=1o9vPQqLhkHo56QXnkGNvNXZiG1kT9bc9 |
| Google Drive folder | https://drive.google.com/drive/folders/1HaCoYIp-8kV4gOK3whqcj8y68yqXUH8m |
| Jira project HD | https://dataforest.atlassian.net/browse/HD |
| Jira epic HD-1130 Security & Stabilization | https://dataforest.atlassian.net/browse/HD-1130 |
| Jira epic HD-1133 DevOps (Security & Stabilization) | https://dataforest.atlassian.net/browse/HD-1133 |
| Figma redesign, page Ui Screens | https://www.figma.com/design/1A2MbjPP6tOMQTbjfkHC37/HLTHNC_upd-13-oct?node-id=189-122 |
| Stage | https://app-stage.hospital.com/en |
| Prod | https://app.hospital.com |
| BA session with client, 2026-12-04 (recording) | https://fathom.video/share/aC9isyZoKREfHEqrcYi7knkQARUBzyR8 |
| Daily, 2026-12-04 (recording) | https://fathom.video/share/n2v5xqtsvyUV8s4icPXKPmKSfj8M8-zV |

Repositories (github.com/dataforest-ai): hospitalcom_frontend, hospitalcom_backend, hospitalcom_ai-service, hospitalcom-integrations-service, hospitalcom_scraping, hospitalcom_content-generation, hospitalcom_streamlit-ui, hospitalcom_monitoring, hospitalcom-terraform, hospitalcom_docs.

## Team (roles)

DataForest: PM; tech lead and code review; delivery head; frontend (redesign); backend x2; QA and autotests; DevOps.

Client side: product owner (product, data, priorities decisions); product and design lead (runs meetings); one more stakeholder. Design by an external design contractor; the product owner comments in Figma from a shared account.

## Phases

### Phase 1 (MVP)

Launch target mid to late January, date flexible (source says January 2026; year to confirm).

- New site design.
- Home: search leads to AI chat.
- Find Care: search, results, doctor and clinic profiles.
- AI chat with booking inside.
- Booking (already built).
- Patient account, bookmarks.
- Providers: profile, appointments, Stripe subscription.
- SEO for launch regions only.
- English only. Notifications by email and SMS.
- Provider cabinet stays as is, only styles move over.

### Phase 2

- More US states and Canadian provinces.
- Global Care and facilitators (business model not decided).
- Care Journeys in chat.
- Notification bell and browser notifications.
- Account switching.
- Other languages.

## Client decisions (BA session 2026-12-04, confirmed by product owner)

- Home search leads to the AI chat. Filters are the same lists as on Find Care, passed into the chat.
- Home categories are static, top 6. Voice input is nice to have.
- "Explore primary care" leads to results filtered by primary care.
- Booking is in MVP. Booking in chat is needed. Appointments are in the account menu, not only in chat.
- MVP needs both doctors and clinics. How they relate is the product owner's decision.
- Bell: not MVP. Language field: not needed. Account switching: later. Clinic bookmarks: if quick.
- Launch: one US state plus Ontario, English only.

### Data

- New approach (product owner's data spec): base is government registries NPPES (NPI) and CMS data. Existing Zocdoc and Healthgrades scraping only supplements them.
- No new aggregator scraping.
- Descriptions and reviews are AI summaries; third-party texts are never shown verbatim. Rating is an aggregate from several sites.
- The site never had its own user reviews (only buttons). If the client wants them, it is new work.
- Slots, languages and "accepting new patients" exist only for claimed profiles.

## Open questions to the client

- Is the product owner's data spec the source of truth? Which US state launches? Do clinic site crawling and Google Maps scraping for Canada stay in the plan?
- SEO: are old pages replaced by expandable texts under "+"? How do they relate to search?
- Search in header, on home, on Find Care: where each leads, AI or regular. Is radius removed? Location logic.
- Booking: modal on any page or only in profile and chat? Who receives bookings: only Enhanced or any claimed profile? What happens to Request appointment on unclaimed profiles?
- Clinic and doctor: relation, booking into a clinic, clinic claim.
- Reviews: only summaries, or also own user reviews.

## Process

- The site is rebuilt part by part, as a pipeline. Per part: BA describes, frontend lays it out on dev (parts without backend are switched off), backend builds what is new, QA tests, fixes.
- Order: home, Find Care, search results, for providers, doctor profile, clinic, booking, chat, login, cabinets, SEO, notifications, admin.
- Backend is currently closing security items from the design contractor's report: critical first, then medium.
- Jira flow: code review by tech lead, Ready for Testing, QA (at least smoke), deploy to dev. Direct merge into master is not allowed.
- BA page descriptions go to GitHub as md (BA workspace), linked from the WBS. QA writes autotests from them.
