# MVP scope: sources from calls

Working notes beside [mvp-scope](https://github.com/dataforest-ai/hospital_ba/blob/main/live/mvp-scope.md). Not a requirement. Statements from Fathom calls, checked against transcripts. Speaker labels in the client calls are unreliable; the role is set by content. The 12-04 verdicts wait for the client project lead.

Voice input and clinic bookmarks: "cut if costly" (client 12-04). Growth Partner, video visit and launch state questions come from the pages, not from the calls.


## Launch, timeline, geography, language

| Module | Feature | What was said | Verdict | Who | Call date | Link |
|---|---|---|---|---|---|---|
| Launch | Launch date | SUPERSEDED by 2026-12-04. Jan 1 is the goal; launch with anything, cut whatever is needed. "our goal was to launch January 1st. It still is" / "we're willing to remove whatever features we need to postpone" | MVP by Jan 1 (superseded) | client | 2026-11-30 | [20:35](https://fathom.video/calls/917309649?timestamp=1235) |
| Launch | Launch date | Jan 1 is not rigid; a couple of weeks of wiggle room, mid or end of January is fine, quality first. "mid-January, like, even like end of January is good" | MVP, target mid to late January | client | 2026-12-04 | [06:11](https://fathom.video/calls/925593637?timestamp=371) |
| Launch | Phasing | SUPERSEDED by 2026-11-30. Client wants Global Care quickly, by end of February, in parallel with security fixes. "що ми GlobalCare розробили умовно до кінця лютого, як вони хочуть" | MVP Global Care by end Feb (superseded) | team retold (account manager) | 2026-11-25 | [01:27](https://fathom.video/calls/914433715?timestamp=87) |
| Launch | Geography | Ready to launch in one US state (example Texas) to make it easier and get data 100% right. "if we have to pick one state, like Texas, for example, and we get it 100% right in Texas ... we're okay with that" | MVP: one US state | client | 2026-11-30 | [25:56](https://fathom.video/calls/917309649?timestamp=1556) |
| Launch | Geography | Launch in one US state and one Canadian province; the province is Ontario. "If I understood it right, you want to launch in one state in USA and one province in Canada. Yes." / "No, Ontario." | MVP: one US state + Ontario | client | 2026-12-04 | [16:21](https://fathom.video/calls/925593637?timestamp=981) |
| Launch | Geography | More states and provinces come in phase two. "the phase two for you is globalization, basically. More states, more provinces." (confirmed) | Postpone (phase 2) | client confirmed BA summary | 2026-12-04 | [23:58](https://fathom.video/calls/925593637?timestamp=1438) |
| Launch | Language | English only; French added when Quebec is targeted. "So the whole website will be in English, and then we will add French when we go to Quebec" | MVP English only; French postpone | client | 2026-12-04 | [16:21](https://fathom.video/calls/925593637?timestamp=981) |
| Launch | Language | Spanish (for Global Care / Mexico) not for MVP. "it's not going to be for the MVP, we just don't have the capacity" | Postpone (phase 2) | client | 2026-12-04 | [18:16](https://fathom.video/calls/925593637?timestamp=1096) |
| Patient profile | Language switcher | Language switch in the user profile has nothing to switch while the site is English only. "there's no language, basically, to change, because it's only English for now" | Drop for MVP | client | 2026-12-04 | [17:44](https://fathom.video/calls/925593637?timestamp=1064) |

## Design and redesign

| Module | Feature | What was said | Verdict | Who | Call date | Link |
|---|---|---|---|---|---|---|
| Design | Visual fidelity | Screens must look almost identical to the Sigma Figma and be consistent. "they have to look almost identical ... we don't care if it's like a couple of pixels" | MVP (must) | client | 2026-11-30 | [12:55](https://fathom.video/calls/917309649?timestamp=775) |
| Design | Final Figma | Final Figma pending until comments are resolved; functionality unchanged, minor tweaks only. "Nothing major, I don't think so, because everything is the same" | MVP (functionality as in current Figma) | client | 2026-12-04 | [09:29](https://fathom.video/calls/925593637?timestamp=569) |
| Design | Redesign priorities | For Jan 1: Find Local Care, header/footer, doctor profile, patient profile redesign; chat redesign also in. "у нас приоритет переделать локалкер под их дизайн, переделать хеддер-футер ... профіль доктора, профіль пацієнта" | MVP | team retold (BA) | 2026-12-01 | [19:25](https://fathom.video/calls/920332160?timestamp=1165) |
| Design | Trade-off | Client is ready to cut functionality to launch on time with the new look. "Вони готові этот функціонал урезати. Лишь бы 1 января воншаться." | Principle: cut features over date | team retold (BA) | 2026-12-01 | [41:55](https://fathom.video/calls/920332160?timestamp=2515) |

## Homepage

| Module | Feature | What was said | Verdict | Who | Call date | Link |
|---|---|---|---|---|---|---|
| Homepage | Full redesign | Homepage redesigned with all its functionality. "The whole functionality from here will be developed, basically. You need it, it's all needed." (confirmed) | MVP | client confirmed BA summary | 2026-12-04 | [20:37](https://fathom.video/calls/925593637?timestamp=1237) |
| Homepage | Search destination | Main search leads to the AI chat (leaning), but the client will confirm with its UX designer. "We're thinking AI chat, but let us get back to you on that" | Undecided | client | 2026-12-04 | [07:42](https://fathom.video/calls/925593637?timestamp=462) |
| Homepage | Category tiles | Static top six categories for the start; popularity-driven tiles not needed for MVP. "To simplify the start, it's not important for the MVP, so static is easier. So let's do static." | MVP static; dynamic postpone | client | 2026-12-04 | [11:00](https://fathom.video/calls/925593637?timestamp=660) |
| Homepage | Voice input | Nice to have; postpone if it takes long. "if it's going to take long, you are okay with postponing that feature ... it would be nice to have" | Undecided (postpone if costly) | client | 2026-12-04 | [11:31](https://fathom.video/calls/925593637?timestamp=691) |

## AI chat

| Module | Feature | What was said | Verdict | Who | Call date | Link |
|---|---|---|---|---|---|---|
| AI chat | Chat in MVP | Chatbot is part of the launch scope; needs re-testing since earlier issues. "get back to the chat now and start testing it and make sure he actually, like, behaves properly" | MVP | client | 2026-11-30 | [37:45](https://fathom.video/calls/917309649?timestamp=2265) |
| AI chat | Chat behaviour | Chat recommends doctors and facilitators and helps with symptoms; client never liked how it talks. "этот чат-бот должен выдавать тебе рекомендации врачей ... фасилитаторов ... помогать при какой-то симптоматике" | MVP (facilitator part follows Global Care) | team retold (BA) | 2026-11-27 | [20:04](https://fathom.video/calls/915853312?timestamp=1204) |
| AI chat | Booking inside chat | Booking from the doctor pop-up inside the chat (UX proposal). "Ideally, yes, that they can just stay in the chat in order to do that" | MVP | client | 2026-12-04 | [19:39](https://fathom.video/calls/925593637?timestamp=1179) |
| AI chat | Care journeys (folders) | Care journeys in the chat are phase two. "Here I saw you have care journeys, that's phase two ... we do not develop that for the MVP ... Yes, okay." | Postpone (phase 2) | client confirmed | 2026-12-04 | [18:22](https://fathom.video/calls/925593637?timestamp=1102) |
| AI chat | Appointments location | Appointments must be reachable from the profile dropdown, not only inside the chat. "it should definitely be somewhere in the drop-down for them" | MVP (design gap) | client | 2026-12-04 | [29:08](https://fathom.video/calls/925593637?timestamp=1748) |

## Find Local Care (directory, search, provider pages)

| Module | Feature | What was said | Verdict | Who | Call date | Link |
|---|---|---|---|---|---|---|
| Find Local Care | Logic | Logic and scope unchanged; only minor changes. "everything, everything's the same" | MVP (as built, redesigned) | client | 2026-11-30 | [24:45](https://fathom.video/calls/917309649?timestamp=1485) |
| Find Local Care | MVPA scope | MVPA = chatbot, local care in Texas, SEO pages for Texas, Texas providers, claim profile, user profile and booking; without Global Care. "pretty much" | MVP | client confirmed BA summary | 2026-11-30 | [34:23](https://fathom.video/calls/917309649?timestamp=2063) |
| Find Local Care | Search and provider profiles | Full Find Care search, search page, click-through to provider profiles. "So you want that, the Find Care search, full functionality ... The ability to click on the provider's profiles." | MVP | client | 2026-12-04 | [12:47](https://fathom.video/calls/925593637?timestamp=767) |
| Find Local Care | Explore Primary Care | Button opens provider search with the category pre-filtered. "it leads you to the search providers here with, like, a therapist autofilter" | MVP | client | 2026-12-04 | [12:32](https://fathom.video/calls/925593637?timestamp=752) |
| Find Local Care | Bookmark doctor | Patient can bookmark a doctor (part of described phase 1 flow). "find the doctor there. Bookmark the doctor." | MVP | client confirmed BA summary | 2026-12-04 | [20:37](https://fathom.video/calls/925593637?timestamp=1237) |
| Find Local Care | Bookmark clinic | Clinic bookmarks were never built; leave out if it is an undertaking. "If it's going to be an undertaking ... we can just be, leave it out" | Undecided (postpone if costly) | client | 2026-12-04 | [20:37](https://fathom.video/calls/925593637?timestamp=1237) |
| Find Local Care | Clinic vs provider | Whether MVP has only providers or both clinics and providers left open for the client lead. "I think this is again the [client lead's] area. We'll discuss internally." | Undecided (superseded in same call, see next row) | client | 2026-12-04 | [22:29](https://fathom.video/calls/925593637?timestamp=1349) |
| Find Local Care | Clinic vs provider | Both clinics and doctors are needed; how they connect is still open and may differ for Canada (mostly clinics) and the US (mostly providers). "I think it's important to have both clinics and doctors" / "I just can't remember what we agreed on" | MVP both entities; linking logic undecided | client | 2026-12-04 | [23:58](https://fathom.video/calls/925593637?timestamp=1438) |
| Find Local Care | Video visit | Video visit is only a booking type; no video call inside the platform; never formally decided. "у нас не будет видео визита внутри госпиталь.com это просто выбор на бугенха" | Undecided (retold) | team retold (BA) | 2026-12-01 | [11:56](https://fathom.video/calls/920332160?timestamp=716) |

## Booking

| Module | Feature | What was said | Verdict | Who | Call date | Link |
|---|---|---|---|---|---|---|
| Booking | Booking | SUPERSEDED later in the same call and on 2026-12-04. Backend, analytics, booking can be pushed back to launch ASAP. "things like backend, analytics, booking, like, all of those things can get pushed back" | Postpone (superseded) | client | 2026-11-30 | [20:50](https://fathom.video/calls/917309649?timestamp=1250) |
| Booking | Booking | SUPERSEDED by 2026-12-04. Booking already built, no need to strip it. "we already have the booking implemented as far as I understand, so we don't need to strip it down" | MVP | client | 2026-11-30 | [35:45](https://fathom.video/calls/917309649?timestamp=2145) |
| Booking | Booking | SUPERSEDED by 2026-12-04. Client named Booking as a low-priority feature that can be removed if early January is at risk. "можна прибрати деякі love priority feature, одну з яких він назвав Booking" | Postpone if late (superseded) | team retold (account manager) | 2026-12-03 | [00:00](https://fathom.video/calls/923474654?timestamp=0) |
| Booking | Booking | Booking was only an example of a postponable feature; it is (almost) built, so include it. "so if we have it, it would be nice" | MVP | client | 2026-12-04 | [13:24](https://fathom.video/calls/925593637?timestamp=804) |
| Booking | Booking access | Unclear whether booking is open to any claimed provider or unlocked by the paid plan ($100); BA to double-check. "I think it's always a feature that gets unlocked with $100" / "I think the booking is available as soon as they make a profile" | Undecided | client | 2026-12-04 | [20:00](https://fathom.video/calls/925593637?timestamp=1200) |

## Provider plans, claim, provider portal

| Module | Feature | What was said | Verdict | Who | Call date | Link |
|---|---|---|---|---|---|---|
| Provider portal | Claim profile | Claim profile stays; providers enrich profiles over time. "But the claim profile still stays the same." | MVP | client | 2026-11-30 | [25:56](https://fathom.video/calls/917309649?timestamp=1556) |
| Provider portal | Portal layout | No new portal designs; keep the current portal layout with new global styles; client to check with designers. "I think the provider portal was actually pretty good with what you guys did" | MVP (current layout, restyled) | client | 2026-12-04 | [14:43](https://fathom.video/calls/925593637?timestamp=883) |
| Provider portal | Provider profile and bookings | Provider creates a profile and receives bookings from patients. "The provider is able to create the profile, able to get the bookings from the users" | MVP | client confirmed BA summary | 2026-12-04 | [23:20](https://fathom.video/calls/925593637?timestamp=1400) |
| Provider plans | Subscription (Stripe) | Subscription plans are the monetization and a key tool; provider links a card via Stripe. "That's the source of the monetization. And one of our key primary tools to have." | MVP (must) | client | 2026-12-04 | [23:48](https://fathom.video/calls/925593637?timestamp=1428) |
| Accounts | Patient/provider switch | Switching between patient and provider profiles: nice to have later, leave out depending on effort. "one of those things that's nice to have later, but you can leave it out" | Postpone (phase 2, effort-dependent) | client | 2026-12-04 | [28:33](https://fathom.video/calls/925593637?timestamp=1713) |

## Notifications

| Module | Feature | What was said | Verdict | Who | Call date | Link |
|---|---|---|---|---|---|---|
| Notifications | In-app notification bell | Not needed for MVP; email and SMS already cover booking events. "I think that it's just not necessary for MVP right now" / "for now, definitely not for MVP, and then we can think about it" | Postpone (phase 2) | client | 2026-12-04 | [26:43](https://fathom.video/calls/925593637?timestamp=1603) |

## SEO pages

| Module | Feature | What was said | Verdict | Who | Call date | Link |
|---|---|---|---|---|---|---|
| SEO | Page per specialty per city | Client lead wants a separate SEO page for every specialty in every city. "він хоче щоб для кожного спеціальності врачей в кожному місті ... отдельно була страниця" | Requirement (scale undecided) | team retold (BA) | 2026-11-27 | [20:57](https://fathom.video/calls/915853312?timestamp=1257) |
| SEO | SEO pages for launch region | SEO pages for Texas are part of the MVPA. (BA list confirmed "pretty much") | MVP | client confirmed BA summary | 2026-11-30 | [34:23](https://fathom.video/calls/917309649?timestamp=2063) |
| SEO | SEO scope | SEO optimisation only for the chosen state and province; client to confirm with the client lead. "this will have to check with [client lead]" / "this SEO optimization, basically, also is in the scope for the chosen states. Yes" | MVP for launch region (pending client lead confirmation) | client | 2026-12-04 | [18:22](https://fathom.video/calls/925593637?timestamp=1102) |

## Data (directory data)

| Module | Feature | What was said | Verdict | Who | Call date | Link |
|---|---|---|---|---|---|---|
| Data | Data source | Public registries (NPPES, CMS) become the backbone; already scraped data is appended to their IDs; no further scraping of ZocDoc / Healthgrades. "the backbone of the data is going to come from ... publicly available sources" / "So we do not scrape ZocDoc and health grades anymore." | MVP (must) | client | 2026-11-30 | [25:56](https://fathom.video/calls/917309649?timestamp=1556) |
| Data | Unmatched records | Records not found in NPPES/CMS are set aside for review, treated as likely traps or bogus listings. "we can. We of put it aside, and we can review it if we need to add it" | MVP | client | 2026-11-30 | [39:11](https://fathom.video/calls/917309649?timestamp=2351) |
| Data | Copied texts | Copied profile texts (About Me) are not allowed; must be paraphrased. "We cannot do that." / "it has to be paraphrase." | MVP (must) | client | 2026-11-30 | [40:57](https://fathom.video/calls/917309649?timestamp=2457) |
| Data | Google Maps enrichment | Google Maps API (e.g. opening hours for AI search) not required on day one. "that's also not required on day one" | Postpone | client | 2026-11-30 | [25:56](https://fathom.video/calls/917309649?timestamp=1556) |
| Data | Data collection and retention | Questions on data collection and retention deferred to the client lead. "I wanted to ask about the data, collection, retention, and stuff like that, but I think we will discuss it later" | Undecided | client / BA | 2026-12-04 | [25:29](https://fathom.video/calls/925593637?timestamp=1529) |
| Data | Data ownership and access | Client must own and access everything (database, accounts); work from client accounts where possible. "we should own our data, like everything that you guys built that we're paying for, we should have access to and own it" | MVP (must, non-functional) | client | 2026-11-30 | [44:53](https://fathom.video/calls/917309649?timestamp=2693) |

## Global Care (medical tourism)

| Module | Feature | What was said | Verdict | Who | Call date | Link |
|---|---|---|---|---|---|---|
| Global Care | Concept | SUPERSEDED (Global Care postponed on 2026-11-30). Scraping of international clinics dropped because the design vendor said scraping is not allowed; Global Care becomes a simple landing with a form that goes to partner facilitators. "Им это Сигма провайдера сказали, что скрапить нельзя" / "они хотят обычный ландос, на котором будет обычная форма" | Drop scraping; landing + form (timing superseded) | team retold (BA) | 2026-11-27 | [05:03](https://fathom.video/calls/915853312?timestamp=303), [12:30](https://fathom.video/calls/915853312?timestamp=750) |
| Global Care | Core flow | User reads about procedures, fills a form; the lead goes to the client or the facilitator (email or account). "the main scope, to basically get a lead that will be later on led to get a procedure" | Scope of GC (postponed, see below) | client | 2026-11-30 | [24:07](https://fathom.video/calls/917309649?timestamp=1447) |
| Global Care | Facilitator backend | Facilitator dashboard not mandatory; leads can be tracked manually (pen and paper, Excel). "backend for facilitators is not mandatory to be able to launch" | Postpone | client | 2026-11-30 | [20:50](https://fathom.video/calls/917309649?timestamp=1250) |
| Global Care | Facilitator cabinet | Facilitator registration and cabinet not required; leads by email are acceptable since there will be about two facilitators. "їм все равно" | Postpone (retold, consistent with 11-30) | team retold (BA) | 2026-12-01 | [26:41](https://fathom.video/calls/920332160?timestamp=1601) |
| Global Care | Markets and verticals | Narrowed to one or two countries (Mexico, possibly Costa Rica) and a few verticals (some dental procedures). "we picked, you know, like one or two countries, like Mexico and Costa Rica, possibly" | GC scope (postponed) | client | 2026-11-30 | [20:50](https://fathom.video/calls/917309649?timestamp=1250) |
| Global Care | AI chat on GC page | Client would love the AI chat on the Global Care page as the main selling point. "we would love to incorporate the AI chat here" | Undecided (GC postponed) | client | 2026-11-30 | [20:50](https://fathom.video/calls/917309649?timestamp=1250) |
| Global Care | Clinic data | No data work; a few placeholder clinic profiles filled manually per partner facilitator. "for now we're going to have placeholders of the clinic profiles, which is going to be just a few of them" | GC scope (postponed) | client | 2026-11-30 | [42:42](https://fathom.video/calls/917309649?timestamp=2562) |
| Global Care | Timing | Global Care not in the January launch (vendor design pages arrive from mid-December, one page at a time); launch local care first, add Global Care when designs exist. "We won't be able to launch with global" / "redesign, security fixes, then we launch, and after that, we add the global care" | Postpone (phase 2) | client | 2026-11-30 | [32:38](https://fathom.video/calls/917309649?timestamp=1958), [37:30](https://fathom.video/calls/917309649?timestamp=2250) |
| Global Care | Timing | Global no longer a priority; design changes pending. "global уже не стоит в приоритете потому что По нему будут изменения с точки зрения дизайна" | Postpone (retold) | team retold (PM side) | 2026-12-03 | [20:49](https://fathom.video/calls/923474654?timestamp=1249) |
| Global Care | Phase 2 content | Phase 2 = Global Care, facilitator onboarding, care journeys in chat. (BA summary, confirmed) | Postpone (phase 2) | client confirmed BA summary | 2026-12-04 | [23:58](https://fathom.video/calls/925593637?timestamp=1438) |
| Global Care | Business model | Model not final: facilitators (revenue share) and/or clinics directly (local-care-like model). "we haven't really finalized which business model exactly we're going to decide" | Undecided | client | 2026-12-04 | [29:41](https://fathom.video/calls/925593637?timestamp=1781) |

## Platform

| Module | Feature | What was said | Verdict | Who | Call date | Link |
|---|---|---|---|---|---|---|
| Platform | Local vs Global separation | Same backend and frontend, different site sections; client open to exploring separate parts so a local-care outage does not affect Global Care, and to different regulations. "Everything is the same, and everything is the same back-end, same front-end" / "it's a good question to explore" | Undecided | client | 2026-11-30 | [42:42](https://fathom.video/calls/917309649?timestamp=2562), [44:13](https://fathom.video/calls/917309649?timestamp=2653) |
| Platform | Security fixes | Security and stabilisation fixes from the vendor audit come before launch, at DF's cost. (agreed by client) | MVP (precondition) | DF commitment, client agreed | 2026-11-30 | [07:26](https://fathom.video/calls/917309649?timestamp=446) |

## Client data spec (Drive: Hospital.com_Directory_Data_Spec.xlsx, client side, last change 2026-12-04)

https://docs.google.com/spreadsheets/d/1BIAygZC_8ciW3naGv86iOFMXMfLuVf3S/edit

- Rollout tab: phase 1 US all states, all specialties; phase 2 Ontario clinics only, no practitioners, Tier 1 specialties (dental first); phase 3 rest of Canada except Quebec, clinics only. Conflicts with the calls (one US state + Ontario): open question in mvp-scope.
- US clinics: calendar "No booking on day 1" (taken as: clinics have no booking at launch).
- Ratings: aggregate of Zocdoc, Healthgrades, WebMD (+ Google Maps for clinics) and own reviews; Canada: Google Places live with source label, not stored.
- Review summary label: "AI summary of patient feedback from other sites"; report / removal link.
- Claimed-only fields: email, calendar link, visit reasons, awards, care philosophy, languages, next appointment, accepting new patients, appointment types, amenities, payment methods.
- last_verified_at shown on profiles.
- Canada calendar: "Book on clinic site" link only, never scraped availability.
- Insurance: from Zocdoc; normalized carrier and plan list for filters (supports FC-SRCH-09).
- Default procedures and conditions per specialty: separate client list on the client's SharePoint (link in the spec, not opened).
- Matching: auto-publish at score 0.90+, 0.70 to 0.89 manual review, below discard; trap filter drops records with no independent match.
