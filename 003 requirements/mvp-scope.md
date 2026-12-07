# MVP scope

What goes into the first launch, what moves to phase 2, what is cut if it costs too much, and what is not decided.

**State:** agreed with the client side; the client's project lead has not confirmed it yet.
**Launch:** mid to late January 2027. One US state (not chosen yet) and Ontario. English only.

## In the MVP

| Module | What is in | Pages |
|---|---|---|
| Whole site | New design, screens match the Figma almost exactly | [00-shared](pages/00-shared.md) |
| Whole site | Security and stability fixes from the audit, before launch | |
| Home | Full redesign with all its blocks; 6 fixed categories | [01-home](pages/01-home.md) |
| Find Care | Search, results with map, doctor and clinic profiles, "Explore primary care", doctor bookmarks | [02-find-care](pages/02-find-care.md), [03-search-results](pages/03-search-results.md) |
| Clinics and doctors | Both are in the directory | |
| AI chat | The chat, tested again; booking from the doctor card inside the chat | |
| Booking | Booking as built today | |
| Patient | Account; appointments reachable from the account menu | [00-shared](pages/00-shared.md#sh-hdr-04) |
| Providers | Profile, claim, receiving bookings; the cabinet keeps its layout and takes the new styles | [04-for-providers](pages/04-for-providers.md) |
| Plans | Paid plans by card (Stripe) | [04-for-providers](pages/04-for-providers.md#prov-plan-04) |
| SEO | Only for the launch regions | [03-search-results](pages/03-search-results.md#sr-seo-03) |
| Notifications | Email and SMS | |
| Data | Doctors and clinics from US public registries (NPPES, CMS); records not found there are set aside for review; texts from other sites only rewritten, never copied | |
| Data | The client owns and has access to all data and accounts | |
| Data | Rating is an average of reviews from other sites plus Hospital.com's own; review texts are shown only as an AI summary labelled as such | |
| Data | Slots, languages, accepting new patients, awards, visit reasons exist only on claimed profiles | |
| Data | A profile shows the date it was last checked | |
| Booking | Clinics have no booking at launch | |

## Phase 2

| Module | What moves |
|---|---|
| Regions | More US states and Canadian provinces |
| Languages | French (with Quebec), Spanish |
| Global Care | The whole section: landing, lead form, clinic profiles, facilitators, AI chat on the page |
| Facilitators | Sign-up and cabinet; at the start leads go by email |
| AI chat | Care Journeys (folders) |
| Notifications | Notification bell in the site |
| Accounts | Switching between a personal and a provider account |
| Data | Extra data from Google Maps (for example opening hours) |
| Home | Categories ordered by popularity |

## Cut if it costs too much

| Module | What |
|---|---|
| Home | Voice input ([HOME-HERO-08](pages/01-home.md#home-hero-08)) |
| Find Care | Clinic bookmarks ([FC-LAND-07](pages/02-find-care.md#fc-land-07)) |

## Removed

| Module | What |
|---|---|
| Data | Collecting data from ZocDoc and Healthgrades |
| Patient | Language choice in the account |

## Not decided

- Does the home search lead to the AI chat or to the search results?
- How are doctors and clinics linked? Is it the same in the US and in Canada?
- Who gets online booking: any claimed provider, or only the paid plan?
- How far do the SEO pages go: a page per specialty per city, or texts under the results?
- What data is kept about patients, and for how long?
- Is Growth Partner in the MVP?
- Global Care business model: through facilitators, directly with clinics, or both?
- Do local care and Global Care stay one site, or become separate parts?
- Is a video visit only a booking type, or a call inside the site?
- Which US state launches?
- Ontario at launch: clinics only, without doctors (client data spec), or clinics and doctors?
- US data: the client data spec imports all states; are the pages, search and SEO limited to the launch state?
