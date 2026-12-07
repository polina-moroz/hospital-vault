# 03 Search results

**WBS:** HSP0109 Find Care: new design & features · HSP0176 Sigma fixes (search) · HSP0110 Search: QA check of existing logic · HSP0118 Booking · HSP0121 SEO pages
**Design:** [Figma desktop](https://www.figma.com/design/1A2MbjPP6tOMQTbjfkHC37/HLTHNC_upd-13-oct?node-id=40000624-15670) · [Figma first stage desktop](https://www.figma.com/design/1A2MbjPP6tOMQTbjfkHC37/HLTHNC_upd-13-oct?node-id=40000840-24888) · [Figma first stage 1024 / 390](https://www.figma.com/design/1A2MbjPP6tOMQTbjfkHC37/HLTHNC_upd-13-oct?node-id=40001326-117877)
**Page example:** `/en/find-local-care/dentist/austin`

## Summary

The list of doctors matching a search, shown as cards and on a map, with filters, booking from the card and an SEO text block under the list.

## Scope

In scope: the list and the map, filters, sorting, doctor cards with booking, the SEO block.

Not in scope: the booking dialog itself (Booking page), the doctor profile.

## Definitions

- **Claimed profile:** a doctor or clinic profile taken over by its owner.
- **Paid profile:** a profile on the Enhanced plan.
- **Online booking:** booking a specific slot from the doctor's calendar.
- **Appointment request:** a request for an appointment without picking a slot.

---

## SR-LIST. List and map

**User story:** As a patient, I want to see nearby doctors as a list and on a map and narrow them down with filters, so that I can choose the most convenient one.

**Rules**
- SR-LIST-01. The list of cards scrolls on the left; the map takes the full height on the right.
- SR-LIST-02. Above the list: the search field with suggestions (as on Find Care) and filters.
- SR-LIST-03. Filters: date ("Any day"), New patients, Video visits, in addition to the search values.
- SR-LIST-04. The list is sorted by Recommended.
- SR-LIST-05. The map shows a pin for each location of the providers on the current page of the list.
- SR-LIST-06. Clicking a pin opens a preview of that doctor.
- SR-LIST-07. Each card has a bookmark.
- SR-LIST-08. When the search fails, the patient sees an error message, never an empty result.
- SR-LIST-09. When the search is near the patient's own position, distance is counted from that position, not from the centre of the city.
- SR-LIST-10. The header shows what was searched and where (for example "Dentists in Austin, TX") and the number of providers found.

**Acceptance criteria**
- [ ] Given a results page, when it opens, then each pin on the map belongs to a provider on the current page and each provider on the page has at least one pin.
- [ ] Given a results page, when the patient moves to the next page of the list, then the pins change to the providers of that page.
- [ ] Given any filter changed, when the results refresh, then both the list, the count and the map change.
- [ ] Clicking a pin shows the doctor's preview.
- [ ] Given the search fails, when the page loads, then an error message is shown, not "No providers found".
- [ ] Given a search near the patient's own position on the edge of a city, when the results load, then the nearest provider to the patient is shown with the smallest distance.

## SR-CARD. Doctor card and booking from the card

**User story:** As a patient, I want to book or request an appointment directly from the results list, so that I don't have to open each profile.

**Rules**
- SR-CARD-01. The card shows: photo or initials, name, specialty, rating and number of reviews, address, distance, tags New patients and Video visits, bookmark. A paid profile also shows the plan badge.
- SR-CARD-02. A doctor with online booking shows days, slots, an In person / Video switch and a Book button.
- SR-CARD-03. When the chosen visit type is not available, the Book button is inactive.
- SR-CARD-04. Online booking is available only for a profile that is claimed, verified, on a paid plan and has a synced calendar.
- SR-CARD-05. "Request appointment" is shown on every profile.
- SR-CARD-06. A doctor with no free slots has a "View profile" button.
- SR-CARD-07. Clicking the name or the photo opens the doctor profile.
- SR-CARD-08. A provider with several locations has one card. The card shows the location nearest to the patient, or the main location when the patient's location is unknown.
- SR-CARD-09. A paid profile without a synced calendar shows the Request appointment form instead of slots.
- SR-CARD-10. Distance is straight-line, in miles in the US and in kilometres in Canada. When the patient's location is unknown, distance is not shown.

**Acceptance criteria**
- [ ] Given a doctor with online booking, when the card is shown, then days, slots, the In person / Video switch and Book are shown.
- [ ] Given a doctor without video visits, when the patient picks Video, then Book is inactive.
- [ ] Given a doctor with no free slots, when the card is shown, then "View profile" is shown instead of slots.
- [ ] Given an unclaimed profile, when the card is shown, then no slots and no Book button are shown.
- [ ] Clicking the doctor's name opens the doctor profile.
- [ ] Given a provider with two locations, when the results load, then the list shows one card with the nearer address and the map shows two pins.
- [ ] Given a paid profile without a synced calendar, when the card is shown, then Request appointment is shown and no slots.
- [ ] Given a search in Texas, when the cards load, then distance is in miles; given a search in Ontario, in kilometres.
- [ ] Given the patient's location is unknown, when the cards load, then no distance is shown.

## SR-SEO. SEO block under the results

**User story:** As a patient coming from Google, I want to read useful information about the specialty next to the list of doctors, so that I understand what kind of doctor I need.

**Rules**
- SR-SEO-01. Under the results, text sections expand on "+".
- SR-SEO-02. These sections replace the separate SEO pages.
- SR-SEO-03. SEO texts exist only for the launch regions (one US state and Ontario), in English.

**Acceptance criteria**
- [ ] Given a results page in a launch region, when the patient clicks "+", then the section text expands; a second click collapses it.

---

## Open questions

- SR-LIST: Results order: paid profiles first, or best match first?
  Until answered: paid profiles first, then free claimed, then unclaimed.
- SR-LIST: Default sort: Recommended or rating? Do sorting by distance and by number of reviews stay?
  Until answered: Recommended only.
- SR-LIST: New patients and date filters need data that exists only on claimed profiles. What happens to unclaimed profiles when these filters are on?
  Until answered: unclaimed profiles drop out of the list while such a filter is on.
- SR-LIST: Is the search radius removed? When nothing is found in the radius, does the search widen?
  Until answered: the radius does not change.
- SR-LIST: Are clinics a separate list, or mixed with doctors? Do the tabs All Providers, Bookmarked and My Bookings stay?
  Until answered: tabs All Providers and Bookmarked stay as today.
- SR-LIST: What does an empty result show: nearby cities and related specialties, or a message only? With which text?
  Until answered: "No providers found. Try adjusting your filters or searching in a different area".
- SR-LIST: What does the page show while results load?
- SR-LIST: What does the pin preview show?
  Until answered: as the designer draws it.
- SR-CARD: Does a free or unclaimed profile show Request appointment, or only Call and Website? Who receives a request from an unclaimed profile?
  Until answered: SR-CARD-05 is on hold. An unclaimed profile shows its phone number instead of Request appointment; claimed profiles show Request appointment.
- SR-CARD: What is the plan badge called (Approved Provider, Verified), and does a free claimed profile show a badge?
  Until answered: badges as on the current site.
- SR-CARD: Who receives bookings: only paid (Enhanced) profiles, or any claimed profile?
  Until answered: as in SR-CARD-04.
- SR-CARD: Does the booking dialog open on any page, or only in the profile and the chat? The design has the dialog for mobile only.
- SR-SEO: Does the text depend on the chosen specialty and city?
  Until answered: one static text.
- SR-SEO: What happens to the addresses of the current SEO pages: redirect or removal?
  Until answered: the current SEO pages stay as they are.
- SR-SEO: Which US state launches?
