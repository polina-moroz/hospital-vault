# Pages part 1 (00-04): working notes

Working notes beside the page requirements in [pages](https://github.com/dataforest-ai/hospital_ba/tree/main/live/pages). Not a requirement. Holds sources, interim behaviour until the client answers, BA proposals, related Sigma and Jira items, current state on stage.

Source keys: BA 04.12 = product owner side answer at the BA session; Client #N = client answer in Figma comment thread N; Designer #N = designer answer in thread N; Sync 07.12 = agreement between the BA and frontend, not confirmed by the client (rule now, on the confirmation list).

## Team decisions waiting for client confirmation (Sync 07.12)

| ID | Rule |
|----|------|
| HOME-HERO-03 | Empty search without filters is not submitted |
| HOME-HERO-04 | Filters go into the chat (also BA 04.12) |
| HOME-HERO-06, FC-SRCH-03 | Location prefilled from the connection, editable |
| FC-SRCH-05 | Find Care search opens the results page |
| SR-SEO-01..03 | Expandable "+" texts replace SEO pages (product owner words 04.12, retold) |

## Sources of rules

- SH-HDR-02: Client #76 (chat for general questions, page search for exact matching). SH-HDR-04, 06: BA 04.12.
- HOME-HERO-02, 04, 05, 08: BA 04.12. HOME-HERO-07: kept from stage, legally required (BA call). HOME-HERO-09, FC-SRCH-04: SRS v2.4.
- HOME-CAT-02: BA 04.12. HOME-INFO-03: Client #95. HOME-INFO-04: Designer #112, related check HD-867 (Hold). HOME-INFO-05: product owner side #97, #98.
- FC-SRCH-01, 02: Client #85, #87, September comments. FC-LAND-03: Client #94. FC-LAND-04: Designer #83, #84. FC-LAND-05, 07: BA 04.12.
- SR-LIST-01: Client, September. SR-LIST-06: Client and Designer #89. SR-CARD-03: Client #88. SR-CARD-04, 05: Client #86. SR-CARD-06: Client #94.
- PROV-LAND-01: Designer #115. PROV-LAND-02: Client #93. PROV-PLAN-01..04: BA 04.12 (plans unchanged, Stripe in MVP).
- NFR breakpoints: SRS 4.7. Accessibility: Sigma NFR-4.8a. Page load: Sigma NFR-4.1a.

## Interim behaviour until the client answers

Since 2026-12-07 these are in the pages as "Until answered" lines under each open question; this list is kept as the source.

- Global care menu item and Global card: leave as now, lead to the current page.
- Footer: sections, legal and social laid out statically; SEO links block after the answer. Social icons without links or hidden.
- Service pages: built in the new theme from the design system, no mockups.
- Hero search: leads to the chat (matches current stage). Location from connection only, no browser location prompt. Insurance hidden for Canada.
- Categories: backend keeps a group config; frontend renders from it; content after the client lists the groups.
- Distance: not shown; backend does not change radius.
- Highly rated carousels: current logic. Insurers block: laid out, button and logos hidden until answered. Popular specialties and procedures blocks: not removed.
- Results order: Enhanced, then Free, then scraped (current). New patients and date filters: filter on existing data; unclaimed profiles drop out when the filter is on. Radius unchanged. Tabs All Providers / Bookmarked kept. Empty result: current text "No providers found. Try adjusting your filters or searching in a different area".
- Request appointment on unclaimed profile: show phone as today; Request button only on claimed.
- SEO: current SEO pages untouched; "+" block with static text.
- Providers landing: testimonials placeholder texts; FAQ from stage; testimonials button leads to provider sign-up; facilitator join hidden.
- Schedule a call: current placeholder. Plan items kept as listed. New claim model (CR-31): not built.

## BA proposals (in the documents as open questions only)

- Category card opens the results filtered by the specialties of that group.
- "View all specialties": page or drop-down, per the design.

## Related Sigma and Jira items

- Home hero: Sigma A-04 (city by connection without state, wrong Near me city), A-22 (slow insurance search), A-14 (search does not understand symptoms; critical only if hero leads to results).
- Find Care search (HSP0176): N-A1 AI search on stage likely broken by filter format, blocks release; A-13 text search off by flag; A-17 AI failure looks like "nothing found"; D-21 AI fallback partial; A-18 no similarity threshold for AI; A-05 same-name cities picked at random; A-26 location lookup repeated per request; A-24 slow name search; D-07 Quebec not blocked, site not English-only. Jira HD-1052, HD-1024, HD-1029, HD-994. Disclaimer: Sigma D-20.
- Find Care landing: HD-1079 slow popular chips, top clinics and countries.
- Results: Sigma A-01, A-02, A-03, A-27 (pins vs cards), A-23, A-15, A-21, A-10, A-11, A-12 and CR-32 (ranking), A-28 and CR-42 (empty result alternatives). Jira HD-993, HD-1012, HD-1075 (radius auto-expand behind flag), HD-1095.
- Footer: HD-506 (Hold), CR-36 (about 28 SEO links).
- Providers: HD-1028 partner badge link; Sigma D-27 Schedule a call placeholder; D-11 analytics promised in plans; B-05 claimed profile can be claimed again after import; D-28 and CR-31 claim and subscription model; D-25 and CR-14 KYC and licence.

## Current state on stage (for reference)

- Home: one search line, any query opens the AI chat as the first message, Privacy Policy note; no other blocks.
- Find Care: Classic / AI switch; Classic needs specialty and location, optional distance and insurance; carousels; popular specialties with counts; popular procedures to SEO pages.
- Results: header like "Dentists in Austin, TX", count, map with Hide map, Recommended sort, tabs All Providers / Bookmarked; order Enhanced, Free, scraped; SEO article, FAQ and city links under the list; booking only from the doctor page.
- Providers: Free $0, Enhanced $99 per year then $299, Growth Partner custom; sign-up via `/sign-up?role=provider` with admin review; claim by SMS code or email domain; Enhanced via Stripe.

## Cross-check with SRS v2.4 (Drive, SOFTWARE_REQUIREMENTS_SPECIFICATION_v2_4)

Taken into the pages:
- PROV-PLAN-02, 05: Enhanced $299 list, $99 launch promo, renews at list price, cancel anytime, prices editable by Super Admin (SRS 2.2.4, FR-PROV-19).
- FC-LAND-08: guest bookmark leads to sign-up (FR-PAT-11).
- PROV-CLM-03: duplicate lookup by phone and email, "Is this your profile?", manual confirmation (FR-PROV-20).
- SH-GEO-01: Quebec block page on every page load (FR-GEO-02). Stage does not block today (Sigma D-07).
- FC-SRCH-08, 09: city or ZIP with "City, ZIP" suggestions (FR-DIR-05); two-level insurance picker (FR-DIR-07, FR-DIR-15).
- SR-CARD-01, 08, 09: plan badge on Enhanced cards (FR-DIR-09); one card per multi-location provider with nearest location (FR-PROV-02); Enhanced without calendar shows request form (FR-PROF-10).
- SR-LIST-05: one pin per branch (FR-DIR-16).
- NFR: search rendering 2 s for 500 providers (4.1), browsers (4.6).

SRS vs newer decisions (kept as open questions):
- Growth Partner: SRS out of MVP; BA 04.12 retold as "plans unchanged".
- Free and scraped profiles: SRS contact only (Call, Website); Figma answer #86 says Request appointment on every profile.
- Badge: SRS "Approved Provider", no credential check, Free has none; stage shows Verified / Claimed.
- Pin click: SRS opens the profile; Figma thread #89 shows a preview (rule kept: preview).
- Sort: SRS rating default plus distance and review count; Figma shows Recommended.
- Location: SRS browser geolocation, then IP, then region page; Sync 07.12 IP only.
- Claim: SRS phone / email match plus admin check, and asks whether full claim is MVP; stage uses SMS code or email domain.
- Radius: SRS no fixed radius in results (FR-DIR-11) but a radius filter in the hero (FR-DIR-22).
- Sign-up message text differs between SRS and stage.
- Notifications: SRS email only in MVP; project context (04.12) says email and SMS. Affects part 2.

## Fathom calls checked (2026-11-25 to 2026-12-04)

Client calls: BA session 12-04, regroup 11-30. Internal: dailies 12-03, 12-04, kick-off 12-03, FE call 12-01, scope sync 11-27, syncs 11-25, 11-26. Most page questions were not discussed; they stay open.

Partial answers found:
- Hero target: client "thinking AI chat, let us get back to you" (12-04, https://fathom.video/calls/925593637?timestamp=462). Still open.
- Categories: client confirmed static top six (12-04, timestamp=660). Internally the BA described them as the most searched, refreshed automatically (12-04 daily, https://fathom.video/calls/923778817?timestamp=2752): conflicts with "static"; the list of six is still open.
- Launch regions: Ontario confirmed by the client; US state not fixed, Texas only an example (12-04 timestamp=981; 11-30 https://fathom.video/calls/917309649?timestamp=1556).
- Who gets bookings: client voices differed, free after claim vs unlocked with the paid plan; BA to double-check (12-04 timestamp=1200).
- Plans: subscriptions with Stripe card in MVP (12-04 timestamp=1428); analytics may be postponed for launch (11-30 timestamp=1250).
- Claim: "the claim profile still stays the same" (11-30 timestamp=1556). Method not discussed.
- Location: BA reading of Figma is manual pick, no auto detection (12-01 FE call, https://fathom.video/calls/920332160?timestamp=487). Conflicts with Sync 07.12.
- Radius: BA said radius from the city centre was the original requirement (12-01 timestamp=533).
- Find Care main field: BA reads it as keyword search with suggestions, not AI (12-01 timestamp=666). Resolved 2026-12-09: switch off by default, keyword search; name search for doctors and clinics, also in the chat (PR 13).
- Privacy and Terms texts do not exist; client has been asked; on the client question list (12-01 timestamp=1440; 12-04 daily timestamp=2577).
- Old map pin click showed how many providers are in the pin; new Figma lacks it (12-01 timestamp=2880).
- Provider sign-up and sign-in screens are not designed (12-01 timestamp=3125).
- A follow-up with the product owner was agreed for Monday 10:00 (2026-12-07); not in Fathom yet.

## Second pass (2026-12-07): added rules and their sources

- HOME-HERO-10, FC-SRCH-10: city shown with state, same-name cities distinct (Sigma A-04, A-05).
- FC-SRCH-11: AI search applies location and insurance (Sigma A-15). FC-SRCH-12: no false specialty matches (Sigma A-18).
- FC-LAND-09: no flat list on the landing (SRS FR-DIR-24).
- SR-LIST-09: distance from the patient's own position, not the city centre (Sigma A-01, A-02). SR-LIST-10: header and count (stage).
- SR-CARD-10: straight-line distance, miles US, km Canada, hidden without location (SRS FR-CHAT-09b).
- SH-GEO-02: Quebec providers excluded (SRS FR-GEO-04). NFR: 2 s with any filter (Sigma A-21, A-22, A-23, A-24); dashboards desktop first (SRS 4.7).
- PROV-CLM-06: approved application starts on Free (SRS FR-PROV-01a). Upgrade and downgrade question (SRS FR-PROV-12 TBD).
- README: table of differences from SRS v2.4.
- Choice made by the BA assistant between two draft options: footer social icons are hidden until answered (draft: no links or hidden).

## Review pass (2026-12-07): labels, WBS lines, file names

Done after a colleague review: rule vs "Until answered" conflicts removed, label and WBS line under each rule, each rule a `####` heading, file names without spaces (00-shared.md ... 04-for-providers.md), AC "no visible delay" replaced with 3 s (Sigma NFR-4.1a), HOME-INFO-05 retired.

Design note (was HOME-INFO-05): photos of people show different ages and ethnicities (product owner side #97, #98).

Jira: the in-scope WBS rows have no Jira keys yet; the WBS line names the story code and the task.

Daily 07.12 (BA retelling, to confirm with the client):
- Location: browser permission first, then the connection as default, editable (HOME-HERO-06, FC-SRCH-03).
- Old SEO pages removed (SR-SEO-04). Whether the "+" text depends on filters is still open.
- Notifications: email and SMS as now.
- Unclaimed card shows the phone (SR-CARD-05).
- Global Care untouched. Radius probably removed, still open.

Sources of rules the review asked about:
- PROV-PLAN-02 renewal and cancel: SRS 2.2.4 and the current site ("Renews at $299/year. Cancel anytime").
- PROV-PLAN-05: SRS FR-PROV-19. To confirm.
- SR-CARD-08: SRS FR-PROV-02, works on stage.
- SR-CARD-10: SRS FR-CHAT-09b. To confirm (stage uses the visitor's country).
- PROV-CLM-03: SRS FR-PROV-20, not on stage. To confirm.
- PROV-CLM-07, 08, 09, SR-CARD-11: current site, added from the code check.

Code check of stage (backend and frontend, branch stage), basis of the labels. For development:
- PROV-PLAN-05: admin edits list and promo price per plan, synced to Stripe (subscription/admin.py, payments/utils.py); the public pricing text is hard-coded (become-provider/_components/constants/pricing.ts).
- PROV-PLAN-02: Stripe schedule moves renewal to list price (payments/utils.py:413); cancel via scheduled change (payments/views.py:265-330). Live promo value not verified in code.
- PROV-PLAN-04: confirmation email "Your Subscription Is Active" only when Enhanced, not yet approved, paid period valid (subscription/services.py:35-71). No general receipt.
- PROV-PLAN-03: Schedule a call points to https://calendly.com/ (constants/links.ts:7); Growth Partner tier is set by admin by hand.
- PROV-CLM-01/06/09: self sign-up always unapproved, admin approves (user/admin.py:1250-1346); payment step has Skip (ProviderRegistrationPayment.tsx); Free is default tier. Success text "Registration submitted. Thank you for applying..." (messages/en.json SignUpPage.providerRegistration.success). The WBS client-questions tab statement "card and auto-approval" does not match the code.
- PROV-CLM-02/07/08: provider_claim.py:121-413; SMS path leaves is_approved False, email path auto-approves; no phone gives phone_unclaimable.
- PROV-CLM-03: no duplicate lookup; sign-up only searches approved clinics by name and city (ClinicSearchPanel.tsx).
- PROV-CLM-04/05: claim needs is_scraped True; import code not in these repos.
- SR-CARD-08: user/views.py:544-573. SR-CARD-10: unit by visitor IP country, km when unknown (user/serializers.py:464-477).
- SR-LIST-05: pins per clinic location, merged by coordinates, up to 300 (ProvidersMap.tsx, GeoPinsMixin).
- SR-LIST-03: no new patients or date filter in UI; telehealth filter in backend only (user/filters.py:104-136).
- SR-LIST-04: Recommended = pay-per-lead Enhanced, then tier, then rating; other sorts Highest rated, Most reviewed, Nearest, Available today (user/services/ranking.py).
- SR-CARD-02/04/09: no slots on cards, "Book Appointment" or "Learn More"; eligibility Enhanced, approved, not on payment hold, schedule with working days; request_only mode (booking_eligibility.py:30-85).
- FC-SRCH-02: specialty and procedure autocomplete; doctor names in a separate free-text field on results. FC-SRCH-06: Classic / AI toggle (SearchModeToggle.tsx). FC-SRCH-08: label "City (State, Country)". FC-SRCH-09: flat insurance list.
- FC-LAND-01/06/07/08: grids of 4, not carousels; doctor bookmarks yes, clinic no; guest gets toast "Sign up to save providers", no redirect.
- SH-GEO: no Quebec handling. SH-HDR-04: avatar menu Settings, My bookings, Bookmarked, Log out; SH-HDR-05 badges "Provider", "Facilitator".
- HOME-HERO-02/04: text goes to chat as first message; filters not passed, only location. HOME-HERO-06/10: GeoIP country and city only, no state.
- Doctor profile limits 1 / 10: marketing text only, no enforcement.
- Badges: "Approved" on result cards, "Approved Provider" on top cards, for approved non-scraped providers regardless of plan; "Claimed" on the profile hero.

Labels not verified in code (set from stage and design review): SH-HDR-01..03, 06; SH-FTR; SH-SRV; HOME-HERO-01, 03, 05, 07, 08, 09; HOME-CAT; HOME-INFO; FC-SRCH-01, 04, 05; FC-LAND-02..05, 09; SR-LIST-01, 02, 06, 07, 10; SR-CARD-01, 03, 06, 07; SR-SEO; PROV-LAND.
