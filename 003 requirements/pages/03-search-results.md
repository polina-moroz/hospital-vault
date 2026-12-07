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

#### SR-LIST-01
[change] · HSP0109 Frontend: Search results page in new design
The list of cards scrolls on the left; the map takes the full height on the right.

#### SR-LIST-02
[change] · HSP0109 Frontend: Search results page in new design
Above the list: the search field with suggestions (as on Find Care) and filters.

#### SR-LIST-03
[new] · HSP0109 Frontend: Search results page in new design
Filters: date ("Any day"), New patients, Video visits, in addition to the search values.

#### SR-LIST-04
[exists] · HSP0110 Check: ranking by partner tiers
The list is sorted by Recommended by default.

#### SR-LIST-05
[fix A-27] · HSP0176 Fix: map pins do not match the list
The map shows a pin for each location of the providers on the current page of the list.

#### SR-LIST-06
[change] · HSP0109 Frontend: Search results page in new design
Clicking a pin opens a preview of that doctor.

#### SR-LIST-07
[exists] · HSP0109 Frontend: Search results page in new design
Each card has a bookmark.

#### SR-LIST-08
[fix A-17] · HSP0176 Fix: AI search failure looks like «nothing found»
When the search fails, the patient sees an error message, never an empty result.

#### SR-LIST-09
[fix A-01] · HSP0176 Decide & fix: city overrides the user's location · Fix: search by coordinates gives no distance results (A-02)
When the search is near the patient's own position, distance is counted from that position, not from the centre of the city.

#### SR-LIST-10
[exists] · HSP0109 Frontend: Search results page in new design
The header shows what was searched and where (for example "Dentists in Austin, TX") and the number of providers found.

**Acceptance criteria**
- [ ] Given a results page, when it opens, then each pin on the map belongs to a provider on the current page and each provider on the page has at least one pin.
- [ ] Given a results page, when the patient moves to the next page of the list, then the pins change to the providers of that page.
- [ ] Given any filter changed, when the results refresh, then the list, the count and the map change.
- [ ] Clicking a pin shows the doctor's preview.
- [ ] Given the search fails, when the page loads, then an error message is shown, not "No providers found".
- [ ] Given a search near the patient's own position on the edge of a city, when the results load, then the nearest provider to the patient is shown with the smallest distance.

## SR-CARD. Doctor card and booking from the card

**User story:** As a patient, I want to book or request an appointment directly from the results list, so that I don't have to open each profile.

#### SR-CARD-01
[change] · HSP0109 Frontend: Search results page in new design
The card shows: photo or initials, name, specialty, rating and number of reviews, address, distance, tags New patients and Video visits, bookmark.

#### SR-CARD-02
[new] · HSP0118 Booking: new design & features
A doctor with online booking shows days, slots, an In person / Video switch and a Book button.

#### SR-CARD-03
[new] · HSP0118 Booking: new design & features
When the chosen visit type is not available, the Book button is inactive.

#### SR-CARD-04
[exists] · HSP0118 Booking: new design & features
Online booking is available only for a profile that is approved, on a paid plan and has a synced calendar.

#### SR-CARD-05
[change] · HSP0118 Booking: new design & features
An unclaimed profile shows its phone number in place of Request appointment. A claimed profile shows Request appointment.

#### SR-CARD-06
[new] · HSP0118 Booking: new design & features
A doctor with no free slots has a "View profile" button.

#### SR-CARD-07
[exists] · HSP0109 Frontend: Search results page in new design
Clicking the name or the photo opens the doctor profile.

#### SR-CARD-08
[exists] · HSP0110 Check: filters
A provider with several locations has one card. The card shows the location nearest to the patient, or the main location when the patient's location is unknown.

#### SR-CARD-09
[change] · HSP0118 Booking: new design & features
A paid profile without a synced calendar shows the Request appointment form instead of slots.

#### SR-CARD-10
[change] · HSP0110 Check: filters
Distance is straight-line, in miles for providers in the US and in kilometres for providers in Canada. When the patient's location is unknown, distance is not shown.

#### SR-CARD-11
[exists] · HSP0109 Frontend: Search results page in new design
The card of an approved provider shows the "Approved" badge.

**Acceptance criteria**
- [ ] Given a doctor with online booking, when the card is shown, then days, slots, the In person / Video switch and Book are shown.
- [ ] Given a doctor without video visits, when the patient picks Video, then Book is inactive.
- [ ] Given a doctor with no free slots, when the card is shown, then "View profile" is shown instead of slots.
- [ ] Given an unclaimed profile, when the card is shown, then its phone number is shown and no slots, no Book and no Request appointment.
- [ ] Given a claimed profile without online booking, when the card is shown, then Request appointment is shown.
- [ ] Clicking the doctor's name opens the doctor profile.
- [ ] Given a provider with two locations, when the results load, then the list shows one card with the nearer address and the map shows two pins.
- [ ] Given a paid profile without a synced calendar, when the card is shown, then Request appointment is shown and no slots.
- [ ] Given a provider in Texas, when the card is shown, then distance is in miles; given a provider in Ontario, in kilometres, whatever the patient's country.
- [ ] Given the patient's location is unknown, when the cards load, then no distance is shown.
- [ ] Given an approved provider, when the card is shown, then the "Approved" badge is shown.

## SR-SEO. SEO block under the results

**User story:** As a patient coming from Google, I want to read useful information about the specialty next to the list of doctors, so that I understand what kind of doctor I need.

#### SR-SEO-01
[new] · HSP0121 SEO pages: design & scope
Under the results, text sections expand on "+".

#### SR-SEO-02
[new] · HSP0121 SEO pages: design & scope
These sections replace the separate SEO pages.

#### SR-SEO-03
[new] · HSP0121 SEO pages: design & scope
SEO texts exist only for the launch regions (one US state and Ontario), in English.

#### SR-SEO-04
[change] · HSP0121 SEO pages: design & scope
The separate SEO pages are removed.

**Acceptance criteria**
- [ ] Given a results page in a launch region, when the patient clicks "+", then the section text expands; a second click collapses it.
- [ ] Given the address of a former SEO page, when it is opened, then the SEO page is not shown.

---

## Open questions

- SR-LIST: Results order: paid profiles first, or best match first?
  Until answered: paid profiles first, then free claimed, then unclaimed.
- SR-LIST: Do sorting by rating, distance and number of reviews stay next to Recommended?
  Until answered: the sort options of the current site stay.
- SR-LIST: New patients and date filters need data that exists only on claimed profiles. What happens to unclaimed profiles when these filters are on?
  Until answered: unclaimed profiles drop out of the list while such a filter is on.
- SR-LIST: Is the search radius removed? When nothing is found in the radius, does the search widen?
  Until answered: the radius does not change.
- SR-LIST: Do the current filters distance, rating and amenities stay?
  Until answered: they stay.
- SR-LIST: Are clinics a separate list, or mixed with doctors? Do the tabs All Providers, Bookmarked and My Bookings stay?
  Until answered: tabs All Providers and Bookmarked stay as today.
- SR-LIST: What does an empty result show: nearby cities and related specialties, or a message only? With which text?
  Until answered: "No providers found. Try adjusting your filters or searching in a different area".
- SR-LIST: What does the page show while results load?
- SR-LIST: What does the pin preview show?
  Until answered: as the designer draws it.
- SR-CARD: Who receives a request from a claimed free profile? Does a free claimed profile show Request appointment, or only the phone?
  Until answered: as in SR-CARD-05.
- SR-CARD: What is the badge called (Approved, Approved Provider, Verified)? Is it given by plan or by approval? Does a free claimed profile show it?
  Until answered: as in SR-CARD-11.
- SR-CARD: Who receives bookings: only paid (Enhanced) profiles, or any claimed profile?
  Until answered: as in SR-CARD-04.
- SR-CARD: Does the booking dialog open on any page, or only in the profile and the chat? The design has the dialog for mobile only.
- SR-SEO: Does the text depend on the chosen specialty and city?
  Until answered: one static text.
- SR-SEO: Does the address of a removed SEO page lead to the matching results page, or to "page not found"?
- SR-SEO: Which US state launches?

**To confirm with the client**
- SR-CARD-05: an unclaimed profile shows its phone number, a claimed profile shows Request appointment.
- SR-CARD-10: distance unit follows the provider's country.
- SR-SEO-01 to SR-SEO-04: expandable texts under the results replace the separate SEO pages, which are removed.
