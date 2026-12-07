# 01 Home

**WBS:** HSP0104 Hero: search & filters · HSP0162 Specialties: category grid · HSP0103 Home page: other sections
**Design:** [Figma desktop](https://www.figma.com/design/1A2MbjPP6tOMQTbjfkHC37/HLTHNC_upd-13-oct?node-id=40000624-7935) · [Figma 1024 / 390](https://www.figma.com/design/1A2MbjPP6tOMQTbjfkHC37/HLTHNC_upd-13-oct?node-id=40001167-62469)
**Page:** `/en`

## Summary

The home page. A visitor describes a problem in their own words and lands in the AI chat, or picks a care category, or chooses a path: local care, global care, for providers.

## Scope

In scope: hero search with filters, specialty categories, How it works, AI Navigator, Local and Global cards, the providers block, page meta tags.

Not in scope: dynamic ordering of categories, managing categories by an operator, the AI chat itself.

## Definitions

- **Hero search:** the search line with filters at the top of the home page.
- **Category:** a fixed group of specialties shown as a card.

---

## HOME-HERO. Hero search

**User story:** As a patient who doesn't know the medical term, I want to describe my problem in my own words, so that the AI chat can find the right doctor for me.

**Rules**
- HOME-HERO-01. The hero shows the heading "You don't need the medical term. You just need a place to start.", a search line, a microphone icon and three filters: Near me, All insurance, All specialties.
- HOME-HERO-02. Submitting (Enter or the button) opens the AI chat. The typed text is the first message in the chat.
- HOME-HERO-03. A search with an empty line and no filters is not submitted.
- HOME-HERO-04. The selected filters (location, insurance, specialty) go into the chat with the message. The doctors the chat suggests match them.
- HOME-HERO-05. The filter lists are the same as on Find Care: insurances, specialties, locations.
- HOME-HERO-06. Near me is prefilled with the visitor's city detected from their connection. The visitor can change it.
- HOME-HERO-07. Under the search line: "By chatting with us, you are agreeing with our Privacy Policy", with a link to the Privacy Policy.
- HOME-HERO-08. Voice input (priority: nice to have). The microphone turns speech into text in the search line; the visitor can edit it before submitting. When voice input is not delivered, the microphone icon is not shown.
- HOME-HERO-09. The insurance filter applies to US locations only.
- HOME-HERO-10. The prefilled city shows its state or province. Two cities with the same name are told apart by their state or province.

**Acceptance criteria**
- [ ] Given text and no filters, when the visitor submits, then the AI chat opens with that text as the first message.
- [ ] Given text and a specialty and an insurance selected, when the visitor submits, then the doctors suggested in the chat have that specialty and accept that insurance.
- [ ] Given a new visit, when the home page opens, then Near me shows a city with its state or province; the visitor can replace it with another city.
- [ ] Given a visitor in Portland, Oregon, when the page opens, then Near me shows "Portland, OR", not Portland, Maine.
- [ ] Given an empty line and no filters, when the visitor presses Enter or the button, then nothing is sent and the page stays.
- [ ] The Privacy Policy note is shown under the search line and its link opens the Privacy Policy page.
- [ ] Given a Canadian location, when the filters are shown, then the insurance filter is not shown.
- [ ] Given voice input is delivered, when the visitor speaks, then the text appears in the search line and is not sent until the visitor submits.

## HOME-CAT. Specialty categories

**User story:** As a patient, I want to pick a care category, so that I immediately see doctors of the right specialty.

**Rules**
- HOME-CAT-01. The block "Start with the category that fits" shows 6 category cards and a "View all specialties" button.
- HOME-CAT-02. The set and order of categories are fixed.

**Acceptance criteria**
- [ ] The block shows exactly 6 category cards in the same order on every visit.
- [ ] "View all specialties" is shown and opens the list of all specialties.

## HOME-INFO. Other sections

**User story:** As a first-time visitor, I want to understand how Hospital.com works and where to go (local care, global care, for providers), so that I pick the right path.

**Rules**
- HOME-INFO-01. How it works: 3 steps, static text.
- HOME-INFO-02. AI Navigator ("Not sure where to start? Just ask"): text and a picture of a sample conversation. It is not a live chat.
- HOME-INFO-03. The Local card opens `/find-local-care/providers`. The Global card opens `/medical-tourism`.
- HOME-INFO-04. The block "Your patients are already searching…" has a "Get started" button that opens provider sign-up.
- HOME-INFO-05. Photos of people show different ages and ethnicities.
- HOME-INFO-06. The page title, description and social preview match the new page copy; the page declares its canonical address.

**Acceptance criteria**
- [ ] Given the home page at 1280, 1024 and 390 px, when it opens, then every block of the design is present.
- [ ] Clicking the Local card opens `/find-local-care/providers`; clicking the Global card opens `/medical-tourism`.
- [ ] Clicking "Get started" opens provider sign-up.
- [ ] Sharing the home page link in a messenger shows the new title, description and image.

---

## Open questions

- HOME-HERO: Does the hero search lead to the AI chat or to the search results?
  Until answered: it leads to the AI chat.
- HOME-HERO: How is the visitor's location set: prefilled from their connection, asked from the browser first, or picked by hand with nothing prefilled?
  Until answered: prefilled from the connection, no browser prompt.
- HOME-HERO: What does the visitor see when no location can be detected: an empty Near me, or a prompt to pick a region?
- HOME-HERO: What happens when the chat cannot be reached after submitting?
- HOME-CAT: Which 6 categories, and which specialties in each?
  Until answered: the block is laid out; the categories are filled in after the answer.
- HOME-CAT: Where does a category card lead?
  Until answered: to the search results filtered by the specialties of that category.
- HOME-CAT: Is "View all specialties" a page or a drop-down list?
  Until answered: as in the design.
- HOME-INFO: Is the Global card shown while Global Care is out of the MVP?
  Until answered: the card stays and opens the current Global Care page.

**To confirm with the client**
- HOME-HERO-03: an empty search without filters is not submitted.
- HOME-HERO-06: Near me is prefilled with the city detected from the connection.
