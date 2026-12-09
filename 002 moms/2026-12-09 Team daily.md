# 2026-12-09 Team daily

Internal daily, no client. Roles: PM, BA, tech lead (AI chat), backend, frontend, data, QA.

## Action items

| Who | What | When |
|---|---|---|
| BA | Home search: remove the specialty filter, no "Ask AI" suggestion, no chat attachments (done: hospital_ba PR #8) | today |
| BA | MVP feature list in the PM's structure (feature, key logic, phase), short text, Phase 2 items named plainly | today 16:00 |
| PM | Remove the "Ask AI for long requests" line from the message to the client, unless the new Figma shows it | today |
| PM | Ask the client for the texts of the footer pages (7 links); until then the pages are stubs | open |
| PM | Ask the design agency for the new Figma and the designer's contact | open |
| PM | Jira: HD-1303 (search, new filters) to backend; a task to the BA for the feature list; frontend autotest task to QA | today |
| Backend | HD-1303: search with the BA spec; check that the video visits filter works (it exists on the backend, not used before) | about 1 day |
| Backend + frontend | SEO: agree how the SEO block and the old SEO page addresses link to the results page filters | today, after the daily |
| Tech lead | New chat with all fixes on dev; then merge to stage and prod. Do not merge stage to prod for the chat before that | today or tomorrow |
| Tech lead | Review the security pull requests in code review | today |
| Data | US doctors: check against public sources, clean the database of obvious junk (estimate 2 days); ask the former scraper author why clinics have no NPI | today |
| Data + frontend | Target length per profile field (for example About) so the data looks right in the design; count how many profiles have the field empty | open |
| QA | Frontend autotests: Home, Find Care, log in, sign-up, password reset, For providers, profile settings | today |
| QA | Re-test the old chat bugs after the new chat is on dev | tomorrow |

## Decisions and facts

- Home search: one line with keywords, plus location and insurance filters. No separate specialty filter: specialties are typed in the line, as in the results page first field.
- "Ask AI" suggestion for long requests: not built; it was a designer idea, not a client request.
- Chat: no file attachment ("+" in the message field). The client is told.
- Chat in production is not fixed separately: the chat is being rewritten; the production task is on hold.
- Stripe access: still not given, on hold.
- SEO: the separate SEO pages go; the SEO text appears under the search results by city and specialty.
- Footer pages: content comes from the client's other site; no access yet.
- Booking from the chat: choose date and time, confirm. May move into the side panel if the new design puts it there.
- Feature list: high level, to approve the scope with the client on the 17:00 call; questions to the client go separately.
- Provider consent when a clinic adds them: Phase 2.
- Data: the client wants profile data to fill the design; empty fields are counted and reported with a proposal.

## Notes

- Results page filters already have a video visits filter under another name.
- Frontend can test now: Home, Find Care, For providers, log in, sign-up, password reset, profile settings. Not yet: doctor profile, search results (new design pending).
- Bugs in Jira need an epic and an assignee when created.
