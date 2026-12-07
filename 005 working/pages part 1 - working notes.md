# Pages part 1 (00-04): working notes

Working notes beside the page requirements in [pages](../003%20requirements/pages/). Not a requirement. Holds sources, interim behaviour until the client answers, BA proposals, related Sigma and Jira items, current state on stage.

Source keys: BA 04.12 = product owner side answer at the BA session; Client #N = client answer in Figma comment thread N; Designer #N = designer answer in thread N; Sync 07.12 = agreement between the BA and frontend, not confirmed by the client (rule now, on the confirmation list).

## Team decisions waiting for client confirmation (Sync 07.12)

| ID | Rule |
|----|------|
| HOME-HERO-03 | Empty search without filters is not submitted |
| HOME-HERO-04 | Filters go into the chat (also BA 04.12) |
| HOME-HERO-06, FC-SRCH-03 | Location prefilled from the connection, editable |
| FC-SRCH-05 | Find Care search opens the results page |
| FC-SRCH-06 | Free text runs AI search, list values run classic search, no switch |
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
