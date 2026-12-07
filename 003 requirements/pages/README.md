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

Full list of what is in, postponed and not decided: [mvp-scope](../mvp-scope.md).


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
| 00 | [Shared: header, footer, service pages](00-shared.md) | draft, open questions |
| 01 | [Home](01-home.md) | draft, open questions |
| 02 | [Find Care](02-find-care.md) | draft, open questions |
| 03 | [Search results](03-search-results.md) | draft, open questions |
| 04 | [For providers](04-for-providers.md) | draft, open questions |

## How to read a page

- Each section has an ID (for example `HOME-HERO`). Each rule has its own ID (`HOME-HERO-03`). IDs never change and are not reused; use them in Jira tasks and test cases.
- **User story:** who needs the section and why.
- **Rules:** what the page does. Each rule is a heading with its ID, so it can be linked directly (`01-home.md#home-hero-03`). Each rule is checked by QA.
- **Label under the rule:** `[exists]` works this way on stage now; `[change]` exists on stage but works differently, the rule is the target; `[new]` not on stage; `[fix <code>]` a defect found in the Sigma audit, the code names the finding.
- **WBS line under the rule:** the WBS story code and the task the rule belongs to. Jira keys are added when the tasks are created.
- **Acceptance criteria:** Given / when / then checks for QA.
- **Open questions:** not decided yet. Build the "Until answered" behaviour; do not invent anything else. A question without an "Until answered" line blocks only the part it asks about; ask the BA.
- **To confirm with the client:** a rule the team works by now; the client may still change it.

## Differences from SRS v2.4

The current site was built to SRS v2.4. The pages above change part of it. Decided: build as the page says. Open: the page holds an open question with the behaviour to keep until it is answered.

| Area | SRS v2.4 | Now | Status | Rule |
|------|----------|-----|--------|------|
| Home hero | Tagline, chat search line, suggestion tips, 3 shortcut icons | New hero with Near me, insurance and specialty filters passed into the chat | Decided; chat as the target still to confirm | HOME-HERO |
| Home categories | Full grid of about 77 specialty cards on Find Care | 6 fixed category cards on Home | Decided; list of 6 open | HOME-CAT |
| Footer | Privacy, Terms, Become a Provider | Sections, legal pages, social links, providers block | Decided; link list open | SH-FTR |
| Location | Browser location first, then connection, then a region page | Browser location first, then connection, editable | To confirm | HOME-HERO-06, FC-SRCH-03 |
| AI search | AI-Mode switch next to Search | No switch: free text runs an AI search | Open, to confirm | FC-SRCH-06 |
| Hero filters | Insurance, minimum rating, distance radius | Specialty, location, insurance | Open: radius and minimum rating | FC-SRCH |
| Popular specialties, procedures | Shown on Find Care, lead to specialty and procedure pages | Not in the design | Open | FC-LAND |
| SEO pages | Separate pages per specialty, procedure, specialty + city | Expandable texts under the results; separate pages removed | To confirm; details open | SR-SEO |
| Sort | Rating by default, also distance and number of reviews | Recommended by default | Open: other sort options | SR-LIST-04 |
| Results tabs | All Providers, Bookmarked, My Bookings | Not in the design; appointments in the account menu | Open | SR-LIST, SH-HDR-04 |
| Pin click | Opens the provider profile | Opens a preview | Decided | SR-LIST-06 |
| Free and unclaimed cards | Call and Website only, no booking or request | Unclaimed: phone number; claimed: Request appointment | To confirm | SR-CARD-05 |
| Who gets bookings | Enhanced only | Not settled with the client | Open | SR-CARD-04 |
| Growth Partner | Out of the MVP | Shown on the plans block | Open | PROV-PLAN-03 |
| Plan badge | "Approved Provider" for Enhanced, none for Free | "Approved" for every approved provider, "Claimed" on the profile | Open | SR-CARD-11, PROV-PLAN |
| Claim | Phone or email match, then admin check | SMS code (then admin approval) or email on the website's domain (approved at once) | Open | PROV-CLM-02, PROV-CLM-07 |
| Notifications | Email only | Email and SMS, as on the current site | To confirm | README |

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
- How do doctors and clinics relate: can a patient book into a clinic, can a clinic be claimed?

**To confirm with the client (product level)**
- Notifications in the MVP: email and SMS, as on the current site.
