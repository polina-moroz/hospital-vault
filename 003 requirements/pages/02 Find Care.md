# 02 Find Care

**WBS:** HSP0109 Find Care: new design & features · HSP0176 Sigma fixes (search) · HSP0110 Search: QA check of existing logic
**Design:** [Figma desktop](https://www.figma.com/design/1A2MbjPP6tOMQTbjfkHC37/HLTHNC_upd-13-oct?node-id=40000635-25951) · [Figma 1024 / 390](https://www.figma.com/design/1A2MbjPP6tOMQTbjfkHC37/HLTHNC_upd-13-oct?node-id=40001167-87510)
**Page:** `/en/find-local-care/providers`

## Summary

The search landing for local care. A patient searches for a doctor by specialty, procedure or name, location and insurance, or browses highly rated doctors and clinics nearby.

## Scope

In scope: the search form, highly rated doctor and clinic carousels, the insurers block, the check-up block, bookmarks on cards.

Not in scope: the search results page ([03 Search results](03%20Search%20results.md)).

## Definitions

- **Classic search:** a search where every field holds a value picked from its list.
- **AI search:** a search where the main field holds free text.
- **Claimed profile:** a doctor or clinic profile taken over by its owner.

---

## FC-SRCH. Search form

**User story:** As a patient who knows what I need, I want to enter a specialty or doctor name, a location and my insurance, so that I get a list of matching doctors.

**Rules**
- FC-SRCH-01. The form has three fields: specialty, procedure or doctor name; location; insurance.
- FC-SRCH-02. While the patient types in the first field, a drop-down suggests matching specialties, procedures and doctor names.
- FC-SRCH-03. Location is prefilled with the city detected from the patient's connection. The patient can change it.
- FC-SRCH-04. Insurance applies to US locations only.
- FC-SRCH-05. Submitting opens the search results page with the same values applied.
- FC-SRCH-06. Free text in the first field runs an AI search. Values picked only from the lists run a classic search. The page shows no Classic / AI switch.
- FC-SRCH-07. When the AI search fails, the patient sees an error message, never "nothing found".
- FC-SRCH-08. Location accepts a city or a ZIP / postal code. Suggestions show as "City, ZIP".
- FC-SRCH-09. Insurance is picked in two steps: carrier, then plan.
- FC-SRCH-10. A city is always shown with its state or province. Two cities with the same name are told apart, and the search runs for the one the patient picked.
- FC-SRCH-11. An AI search applies the location and insurance the patient set, the same as a classic search.
- FC-SRCH-12. An AI search lists only providers whose specialty matches the request.

**Acceptance criteria**
- [ ] Given the patient types "card", when the drop-down opens, then it lists matching specialties, procedures and doctor names.
- [ ] Given a new visit, when the page opens, then the location field shows a city with its state or province, and the patient can replace it.
- [ ] Given the patient types "Springfield", when suggestions open, then each Springfield is shown with its state; picking "Springfield, IL" gives results in Illinois only.
- [ ] Given the patient types a ZIP code, when suggestions open, then they show as "City, ZIP".
- [ ] Given the patient picks a carrier, when the insurance list opens, then it shows that carrier's plans.
- [ ] Given a specialty, a location and an insurance, when the patient submits, then the results page opens with those three values shown in its filters.
- [ ] Given a Canadian location, when the form is shown, then the insurance field is not shown.
- [ ] Given free text and an insurance, when the patient submits, then every result accepts that insurance and is in the chosen location.
- [ ] Given the free text "dentist who takes Aetna", when the patient submits, then no provider of another specialty is listed.
- [ ] Given the AI search is unavailable, when the patient submits free text, then an error message is shown, not an empty result.

## FC-LAND. Landing blocks

**User story:** As a patient, I want to see highly rated doctors and clinics near me without typing a query, so that I can start browsing right away.

**Rules**
- FC-LAND-01. Two carousels: highly rated doctors and highly rated clinics near the patient's location.
- FC-LAND-02. A card shows: photo or initials, name, specialty, rating, address, bookmark.
- FC-LAND-03. A doctor with no free slots has a "View profile" button on the card.
- FC-LAND-04. The block "Covered by leading insurers" shows insurer logos and a button that opens the insurance page.
- FC-LAND-05. The block "Make time for a check-up" has an "Explore primary care" button. It opens the search results with the primary care filter applied.
- FC-LAND-06. A doctor bookmark works as today: the bookmarked doctor appears in the patient's Saved list.
- FC-LAND-07. A clinic bookmark (priority: nice to have) adds the clinic to the patient's Saved list.
- FC-LAND-08. A guest who clicks a bookmark is taken to sign-up.
- FC-LAND-09. The landing does not show a plain list of all providers. A list appears only after a search.

**Acceptance criteria**
- [ ] Given the page opens, when the carousels load, then they show doctors and clinics with no visible delay.
- [ ] Given a doctor with no free slots, when the card is shown, then it has "View profile".
- [ ] Clicking "Explore primary care" opens the results with the primary care filter selected.
- [ ] Given a signed-in patient, when they bookmark a doctor, then the doctor appears in Saved.
- [ ] Given a guest, when they click a bookmark, then the sign-up page opens.

---

## Open questions

- FC-SRCH: Is the Distance field removed? If it stays, is the radius counted from the city centre, and are results outside it shown further down?
  Until answered: no Distance field; the search radius does not change.
- FC-SRCH: How is the location set: prefilled from the connection, asked from the browser first, or picked by hand?
  Until answered: prefilled from the connection, no browser prompt.
- FC-SRCH: Is a minimum rating filter kept? The design does not show one.
  Until answered: not shown.
- FC-SRCH: Is the first field an AI search or a keyword search with suggestions?
  Until answered: as in FC-SRCH-06.
- FC-SRCH: Does the search understand symptoms ("headache", "back pain") and show the matching specialty?
- FC-SRCH: What does the patient see when nothing in the drop-down matches, or the ZIP code is not found?
- FC-SRCH: On mobile, are the insurance and other filters collapsed under "Advanced filters"?
  Until answered: as in the 390 px design.
- FC-LAND: Which rule puts a doctor or clinic into the "highly rated" carousels?
  Until answered: the selection used on the current site.
- FC-LAND: What does a carousel show when there are no providers near the patient, or the location is unknown?
- FC-LAND: Is the insurance page part of the MVP? May third-party insurer logos be shown?
  Until answered: the block is laid out without logos and without the button.
- FC-LAND: The design has no "Most popular specialties" and "Most popular procedures" blocks and no grid of all specialties, which lead to the specialty and procedure pages. Do they stay?
  Until answered: they are not removed.
- FC-LAND: Is a "not medical advice" disclaimer shown under the search? With which text?
  Until answered: not shown.

**To confirm with the client**
- FC-SRCH-03: location is prefilled with the city detected from the connection.
- FC-SRCH-05: the search opens the results page.
- FC-SRCH-06: free text runs an AI search, list values run a classic search, no switch on the page.
