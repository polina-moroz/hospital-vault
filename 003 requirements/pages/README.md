# Hospital.com: product and page descriptions

## Product

Hospital.com is a health platform for patients in the US and Canada. A patient describes a health concern to the AI chat in plain words, finds a doctor or clinic in the directory (Find Local Care), and books an appointment. Doctors and clinics claim their profiles and pay for a subscription to get more patients.

The site is being moved to a new design page by page, with bug fixes and security fixes from the Sigma report.

## Users

- **Guest:** a visitor who is not signed in.
- **Patient:** a signed-in user with a personal account.
- **Provider:** a doctor or clinic account. Plans: Free, Enhanced.
- **Admin:** reviews provider applications and edits, manages the platform.

## Phase 1 (MVP)

- New site design.
- Home: search leads to the AI chat.
- Find Care: search, results, doctor and clinic profiles.
- AI chat with booking inside.
- Booking.
- Patient account, bookmarks.
- Providers: profile, appointments, subscription paid by card.
- SEO for the launch regions only.
- English only.
- Provider cabinet keeps its function and takes the new styles.

Launch regions: one US state and Ontario. Launch target: mid to late January 2027, date flexible.

## Phase 2

- More US states and Canadian provinces.
- Global Care and medical facilitators.
- Care Journeys in the chat.
- Notification bell and browser notifications.
- Switching between a personal and a provider account.
- Other languages.

## Data

- Doctor and clinic data comes from US government registries (NPPES, CMS). Existing data from third-party sites only supplements it.
- Descriptions and reviews are AI summaries; third-party texts are never shown word for word.
- Rating is an aggregate from several sites.
- Slots, languages and "accepting new patients" exist only for claimed profiles.

## Pages

Order of work: home, Find Care, search results, for providers, doctor profile, clinic, booking, chat, login, cabinets, SEO, notifications, admin.

| # | Page | Status |
|---|------|--------|
| 00 | [Shared: header, footer, service pages](00%20Shared%20-%20header%2C%20footer%2C%20service%20pages.md) | draft, open questions |
| 01 | [Home](01%20Home.md) | draft, open questions |
| 02 | [Find Care](02%20Find%20Care.md) | draft, open questions |
| 03 | [Search results](03%20Search%20results.md) | draft, open questions |
| 04 | [For providers](04%20For%20providers.md) | draft, open questions |

## How to read a page

- Each section has an ID (for example `HOME-HERO`). Each rule has its own ID (`HOME-HERO-03`). IDs never change and are not reused; use them in Jira tasks and test cases.
- **User story:** who needs the section and why.
- **Rules:** what the page does. Each rule is checked by QA.
- **Acceptance criteria:** Given / when / then checks for QA.
- **Open questions:** not decided yet. Do not build a guess; ask the BA.
- **To confirm with the client:** a rule the team works by now; the client may still change it.

## Links

| What | Link |
|------|------|
| Stage | https://app-stage.hospital.com/en |
| Prod | https://app.hospital.com |
| Figma, Ui Screens | https://www.figma.com/design/1A2MbjPP6tOMQTbjfkHC37/HLTHNC_upd-13-oct?node-id=189-122 |
| Jira | https://dataforest.atlassian.net/browse/HD |
| WBS | https://docs.google.com/spreadsheets/d/1QGF-yCZumH0yCCwqh17mR2_B7w0oj971lUIzvVw905I/edit |

## Open questions (product level)

- Which US state launches?
- Notifications in the MVP: email only, or email and SMS?
- How do doctors and clinics relate: can a patient book into a clinic, can a clinic be claimed?
