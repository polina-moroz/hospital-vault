# Client call 2026-12-07 and the client's booking message: working notes

Sources for the changes in the shared repo (PR #1, commit "Launch in the whole US and Canada; booking vs request by profile state..."). Call recording: https://fathom.video/calls/927570825

## From the call

| Topic | What was said | Time |
|---|---|---|
| Regions | Launch in the whole US and Canada instead of one state and one province | [03:05](https://fathom.video/calls/927570825?timestamp=185) |
| Data | Match data already collected with NPPES; a provider missing there is flagged and reviewed by hand; no new collection for the MVP | [10:15](https://fathom.video/calls/927570825?timestamp=615), [10:46](https://fathom.video/calls/927570825?timestamp=646) |
| Data | Phone: ZocDoc, then Google Maps, then Healthgrades; email only from claimed profiles | [07:23](https://fathom.video/calls/927570825?timestamp=443) |
| Data | CMS DAC holds the latest provider-clinic link | [12:00](https://fathom.video/calls/927570825?timestamp=720) |
| Site | One site for the US and Canada; a user in Canada can search the US | [13:36](https://fathom.video/calls/927570825?timestamp=816), [42:28](https://fathom.video/calls/927570825?timestamp=2548) |
| Clinics | Clinic page lists its doctors; request form with a preferred practitioner or "any"; request goes to the clinic account | [16:10](https://fathom.video/calls/927570825?timestamp=970)-[17:42](https://fathom.video/calls/927570825?timestamp=1062) |
| Clinics | Current build: booking is doctor-centric, clinic is optional on a booking; "clinics" set up by a provider are addresses | [32:45](https://fathom.video/calls/927570825?timestamp=1965), [39:30](https://fathom.video/calls/927570825?timestamp=2370) |
| Clinics | Clinic claim by any person with authority: email on the clinic's domain or matching phone, otherwise manual | [35:14](https://fathom.video/calls/927570825?timestamp=2114)-[36:09](https://fathom.video/calls/927570825?timestamp=2169) |
| Clinics | Two account types, clinic and provider, each with its own appointments | [37:41](https://fathom.video/calls/927570825?timestamp=2261), [41:00](https://fathom.video/calls/927570825?timestamp=2460) |
| Search | Home search target and AI switch: waiting for the design team | [45:07](https://fathom.video/calls/927570825?timestamp=2707) |
| SEO | Specialty + city texts, reuse generated content, drop the block where no content | [46:02](https://fathom.video/calls/927570825?timestamp=2762)-[47:15](https://fathom.video/calls/927570825?timestamp=2835) |
| Global Care | Landing pages with forms in the MVP; leads to the admin; facilitator portal phase 2; design in 1-2 weeks | [48:00](https://fathom.video/calls/927570825?timestamp=2880)-[54:40](https://fathom.video/calls/927570825?timestamp=3280) |

PM notes after the call: 5 Global Care landings with a lead form to the admin; clinic registration profile, clinic claimed by a responsible person; doctor-clinic link moved to phase 2; SEO text by city + specialty from the content-generation repo. WBS: search results split into story HSP0237 (Find Care landing stays HSP0109).

## Client message on booking (after the call)

Practitioners lead in search (US and Canada); clinic-first list: med spa, dental, physio, optometry; name search goes to that entity. Unclaimed and claimed free profiles (doctors and clinics): request form only. Booking only for claimed subscribed practitioners. Claimed subscribed clinic: request form with visit type and preferred provider, list of its practitioners linking to their profiles.

## Conflict and gaps (written as open questions in the pages)

- PM notes move the doctor-clinic link to phase 2; the client message needs it for the care team and the preferred provider list.
- Unclaimed profile request: no account and no email, recipient unknown.
- Phone number on unclaimed cards: replaced by the form, or kept next to it.
- Source of the doctor-clinic link and confirmation by the other side.
- Care team on free and unclaimed clinics.
- Paid doctor without slots or calendar.
- "Lead with clinics": order or filter; map pins.
- Name search matching both a doctor and a clinic.
- Canadian doctors: NPPES is US only.
- Clinic plans and price.
- Request form fields outside a paid clinic; guest requests.
- Clinic visibility of bookings made with its doctors.
