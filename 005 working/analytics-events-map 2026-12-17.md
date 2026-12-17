# Analytics: which screen sends which event (for FE, HD-1468 / HD-1685)

Working note. Requirements: [11-analytics](https://github.com/dataforest-ai/hospital_ba/blob/main/live/pages/11-analytics.md), [PCAB-HOME-04](https://github.com/dataforest-ai/hospital_ba/blob/main/live/pages/12-provider-cabinet.md#pcab-home-04). Event names follow the backend PRs #600 (HD-1467) and #618 (HD-1680); changes the backend needs are listed at the end.

## Every event the site sends carries

- the visitor: the signed-in user, or the guest id for a guest;
- the session;
- the date and time (set by the server);
- the campaign parameters (UTM source, medium, campaign, term, content) of the visit, when the visit came from a link with them. The FE reads them on the first page of the visit and sends them with every event of that visit (ANL-EVT-04).

## Events the FE sends

| # | Page / element | Event | Data | Unique | Cabinet (Enhanced) | Admin |
|---|---|---|---|---|---|---|
| 1 | Search results list (classic and AI search): every card on the current page, once per page load | `search_impressions` | place `results`; list of shown profiles (id, doctor or clinic) | once per visitor, provider, day | Search impressions | provider table, CSV |
| 2 | AI chat: the answer with doctor or clinic cards ("Providers found", "Clinics found") | `search_impressions` | place `ai_chat`; the cards in the answer | as 1 | Search impressions | as 1 |
| 3 | Find Care carousels "Highly-rated healthcare providers" and "Highly-rated clinics" (and Home, if it gets the same block): cards shown on screen, including cards brought in by the carousel arrows | `search_impressions` | place `carousel`; the cards shown | as 1 | Search impressions | as 1 |
| 4 | Map on the results page, pins and the pin card | nothing | | | | |
| 5 | Doctor profile or clinic page opened | `profile_view` | provider id, doctor or clinic; source: `results` (list or map pin card), `ai_chat`, `carousel`, `saved`, `site` (another page of the site: care team card, doctor's clinic link, home), `external` (entered from outside the site or the first page of the visit) | once per visitor, profile, day; and per month | Profile views | as 1 |
| 6 | Profile or clinic page: "Show number" (opens the popover with the number, Copy and Call) | `phone_click` | provider id, type; place `profile` | once per visitor, provider, session | Phone number clicks | as 1 |
| 7 | Profile or clinic page: website link (button still to be added to the design) | `website_click` | provider id, type; place `profile` | as 6 | Website clicks | as 1 |
| 8 | The booking form or the request form opens: "Book an appointment" or "Request an appointment" on the profile or clinic page; a slot or "Request appointment" on a results card; "Book online" on a map pin card; a slot or "Book online" on an AI chat card | `booking_interest` (new) | provider id, type; place `profile`, `results`, `ai_chat` | once per visitor, provider, day | Online booking interest | as 1 |

Not sent: the Saved page, bookmarks, "View on map", "Get directions", Copy and Call inside the number popover, opening the chat.

## Events the server records itself (no FE event)

| What | Recorded when | Cabinet (Enhanced) | Admin |
|---|---|---|---|
| Appointment request | the request is sent | Appointment requests | leads (request), provider table |
| Online booking | the booking is made | not in the six numbers (see question 2) | leads (booking) |
| Call to a tracking number | the call ends; date, time, length, status | not in the six numbers | leads (call), no campaign |
| AI chat started; chat that showed doctors or clinics | in the chat service | no | AI chat counts (ANL-CHAT-01) |

Leads (request, booking, call, "Show number" click, website click) are unique once per person, per provider, per 30 days (ANL-EVT-07).

## What the backend PRs need to change

- `search_impressions` places: `results`, `ai_chat`, `carousel`. Remove `map`.
- `profile_view`: add the source (`results`, `ai_chat`, `carousel`, `saved`, `site`, `external`).
- `phone_click`, `website_click`: only place `profile` (cards and chat cards have no number or website).
- New event `booking_interest` with its unique flag.
- Performance block (PR #618): metrics are search impressions, profile views, phone clicks, website clicks, appointment requests, booking interest. Remove chat visits.
- Clinics: the performance block reads `claimed_by.is_enhanced`, which a clinic cannot get until the clinic plan (HD-1636).
- Tracking number: given on Enhanced (doctor and clinic), not by the pay-per-lead switch.
- UTM: not captured anywhere yet (FE and BE).

## Open points

1. Carousel impressions: cards shown on screen, or every card the carousel loads? Proposal: shown on screen.
2. "Appointment requests" in the cabinet: do online bookings count too? A paid doctor with online booking gets few requests, so the number looks empty. Proposal: requests and bookings together. Ask the client together with the "Online booking interest" answer.
3. When does a session end for unique clicks (ANL-EVT-06)? The backend uses an idle gap.
4. Home: the design has no "Highly-rated" block on Home; the client message names Home and Find Care.
