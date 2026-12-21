# Requirements audit 2026-12-21

Scope: hospital_ba `live/pages` 00-17 and `live/mvp-scope.md` (main, after PR #41 and #42). Working notes, not requirements.

Mechanical checks: no duplicate IDs, no broken anchors, no em-dash, tech-scan hits are false positives (wbs labels, REV IDs).

Already known, not repeated: collected Ontario doctors (06-clinic, CCAB-TEAM-02 vs DATA-SRC-02); chat history consent gaps; Verified badge with no admin verification; PROV-PLAN-07 form fields; SEO pair vs specialty-only.

## Contradictions

| # | Rule | Conflict | Level |
|---|---|---|---|
| C1 | HOME-HERO AC: Portland, OR prefilled | FC-SRCH-13, FC-SRCH-14 (outside region: All locations) | high |
| C2 | CHAT-HIST-04: staff have no view of chat content | its own AC: "a staff member opens a patient's chat" | high |
| C3 | ANL-EVT-07: leads counted, not billed | PROV-PLAN-06: leads invoiced outside the site | high |
| C4 | ADM-LEAD-01, ADM-LEAD-02: "website click" is a lead | ANL-SRC-01: leads are request, booking, call over 30 s | high |
| C5 | SR-CARD-12: clinic card has only View clinic | SR-CARD-04/05, BOOK-ENT-02 (clinic booking or request from card) | high |
| C6 | CHAT-PRV-03 AC: unclaimed doctor shows phone, no days | SR-CARD-05, BOOK-ENT-01 (Request appointment) | high |
| C7 | BOOK-FORM-05 (chat booking) has no reason, no location | BOOK-FORM-01 (reason required), BOOK-ENT-03 (location on form) | high |
| C8 | BOOK-FORM-04: guest always gets Privacy checkbox | CHAT-ENT-07: not asked again after the chat | high |
| C9 | CLN-SIDE-05 "visit type" = consultation/follow-up/service | BOOK-REQ-05 "visit type" = in person/video | high |
| C10 | BOOK-GST-02: booking held for guest until code | BOOK-REL-02, BOOK-SLOT-04 (does not hold others, first kept) | high |
| C11 | CHAT-PRV-12 Until answered: chat asks the state | CHAT-PRV-07 (does not ask again), CHAT-PRV-01 | high |
| C12 | CCAB-TEAM-06: clinic-created doctor public at once | DATA-SRC-01: Texas doctor without NPI match not shown | high |
| C13 | CCAB-ACC-02: clinic edits services | mvp-scope Phase 2: own services phase 2 | high |
| C14 | SR-CARD-06: no slots shows View profile | BOOK-ENT open question on the same case; SR-CARD-09 | high |
| C15 | PROV-CLM-07, ADM-APP-01: SMS/email claim approved at once | CCAB-TEAM-06: clinic-created profile claim always reviewed (no exception stated) | med |
| C16 | PROV-CLM-05: import does not overwrite own edits | DATA-UPD-02: refresh does not change a claimed profile | med |
| C17 | SH-HDR-05, Definitions: facilitator account and badge | mvp-scope: facilitator portal phase 2 | med |
| C18 | FC-LAND-05: primary care filter | FC-SRCH-01, SR-LIST-02: no specialty filter | med |
| C19 | SR-LIST-21: no Video visits filter in Ontario | DATA-MRG-03, PCAB-ACC-02 allow video in Ontario | med |
| C20 | "Claimed profile" defined differently in 02, 03, 05 | | med |
| C21 | CLN-SIDE-06: phone match confirmed without code | PROV-CLM-02/07: SMS code | med |
| C22 | CHAT-PRV-05: paid first at equal fit | SR-LIST-15: paid always first, on hold last | med |
| C23 | CHAT-NFR-01 (10 s) | CHAT-NFR-02 (indicator after 10 s) | med |
| C24 | BOOK-CNL-09: fixed 24 h for provider | BOOK-CNL-02 window 0-168; PCAB-APT-04 says open in 07 | med |
| C25 | PCAB-HOME-03, PCAB-TAB-04 "verified" = approved | Verified badge (ADM-USR-04, SR-CARD-13) | med |
| C26 | Billing statuses: PCAB-BIL-01 (Active, Pending, ...) | ADM-USR-02 (Paid, Failed, On hold) | med |
| C27 | NTF-LIST: clinic gets "New booking or request" and "New request" | "message once" | med |
| C28 | CLN-REV-05: no rating, no reviews block | CLN-REV-06, ACC-REV-02: text-only reviews | med |
| C29 | 13 scope "profile changes and their review" | CCAB-ACC-02, PCAB-ACC-02: public on save | med |
| C30 | mvp-scope "photos and video in MVP" not decided | its Phase 2 row: profile photo only | med |

## Missing states and gaps

- G1 [high] On-hold profiles: undefined in 03, 05; requests, tracking number, end of hold (SR-LIST-15, PCAB-BIL-03).
- G2 [high] Signed-up, not approved provider: visible in search? receives requests? (SR-CARD-11, PCAB-TAB-04).
- G3 [high] Requests: no exact time, yet "confirms a time" and "time has passed" (PCAB-APT-02, CCAB-REQ-02); no status after suggested times, no expiry (BOOK-REQ-01, ACC-APT-02).
- G4 [high] Reschedule: what happens to the confirmed appointment while pending or declined (BOOK-CNL-10/11).
- G5 [high] Clinic locations: no way to add or edit; schedule per location vs whole clinic (CLN-ACC-07, CCAB-TAB-01).
- G6 [high] Clinic Requests tab: no bookings, wished practitioner, cancel or reschedule (CCAB-TAB-01, CCAB-REQ).
- G7 [high] Video link: no cabinet field (BOOK-SLOT-05, PCAB-ACC-02, CCAB-ACC-02); mvp-scope still asks.
- G8 [high] Leaving a location or clinic: future confirmed bookings (PCAB-LOC-03, CCAB-TEAM-03).
- G9 [high] Unclaimed-profile requests in admin: no patient contact, no handling status (ADM-LEAD-01, BOOK-REQ-03).
- G10 [high] Home categories: no specialty mapping, name typed as keyword (HOME-CAT).
- G11 [high] Date filter "Any day" undefined; "available today" in NFR only (SR-LIST-03).
- G12 [high] Ontario registry undefined; website requirement vs Until answered (DATA-SRC-02).
- G13 [med] SEO block for state, procedure, name, AI search; no DF-SEO standards page (SR-SEO-03).
- G14 [med] Results: loading state, page size, pagination, only one sort, card slot range (03).
- G15 [med] "Search with AI" two meanings (SR-LIST-16, SH-HDR-02); AI panel and guest limits (CHAT-LAY-10).
- G16 [med] Find Care: "near" without radius, unknown location, insurance page address (FC-LAND, FC-INS).
- G17 [med] Doctor page 390 px order misses booking card; "care philosophy" not shown (DOC-PAGE-04, DOC-HERO-03).
- G18 [med] Rating average definition (DOC-REV-01, DATA-MRG-03).
- G19 [med] Guest time zone for deadline (BOOK-CNF-05).
- G20 [med] Sessions: AUTH-SES-01 one session vs AUTH-SES-03 and AC on two browsers.
- G21 [med] Limits and codes stated without DF-BF/P-* reference, no standards page (AUTH-LOCK, AUTH-RST, BOOK-GST-04, CLN-ACC-03).
- G22 [med] Social sign-up: Terms, confirmation, Apple relay email, existing email; reset message enumerates (AUTH-REG, AUTH-LOGIN-05).
- G23 [med] Patient Appointments misses location, type, decline reason, suggested times, video link; guest bookings after sign-up (ACC-APT-02).
- G24 [med] Analytics unique per day/month vs 30 days; "recorded" call; voicemail; tracking numbers on downgrade (ANL-EVT-05, ANL-CALL).
- G25 [med] Role access: Manager and analytics CSV, GC inquiries, patient names in analytics.
- G26 [med] Deletion: active subscription, future bookings, clinic-created profiles, deactivation (ADM-REM-02, PCAB-ACC-03, CCAB-ACC-01, ADM-USR-03); deleted patient's pending requests (ACC-PRV-05).
- G27 [low] Sign-in always lands on Home, no return to origin (AUTH-LOGIN-04).
- G28 [low] PROV-CLM-11: doctor outside Texas or Ontario signs up.

## Open questions answered elsewhere or without Until answered

- Q1 DOC-BOOK request content and time zone: answered by BOOK-REQ-01..06, BOOK-SLOT-03; rating after claim by DATA-UPD-02.
- Q2 BOOK-REQ "Can a guest send a request?": NTF-LIST-01 and BOOK-GST AC assume yes.
- Q3 BOOK-ENT no slots: answered by SR-CARD-06 (see C14).
- Q4 mvp-scope video visit question: answered by BOOK-SLOT-05 (see G7).
- Q5 PROV-PLAN upgrade place: PCAB-BIL-01. 00 open question tagged SH-ACC (no such section).
- Q6 No Until answered: HOME-CAT mapping, 03 loading, FC-LAND empty location, DOC-REV-02/04, DOC-PAGE-06, AUTH-RST code validity, AUTH-SES length, BOOK-GST wrong entries, ANL-EVT cookies, ADM-ROLE-04 idle, DATA-SRC-01 review, GC-FORM-01 fields; PCAB-REV-02 and CCAB-REQ-04 Until answered under the wrong question.

## Low

- Addresses without /en (SH-HDR-01, HOME-INFO-03, PROV-LAND-04).
- SR-LIST-23 "wider area" vs no radius.
- NFR 2 s for 500 providers: no target for state or country search, AI search.
- DATA-MRG-01 "name matches closely" without threshold; CCAB-TEAM-06 20 a day and ANL-CALL 30 s with no source.
- PCAB-HOME-01 step vs criterion; PCAB-APT-02 "patient is new" no source.
- ANL-SRC-01 misses Book Appointment on Saved.
- "Preferred provider" vs "Wished practitioner".
- mvp-scope: Custom plan and pay-per-lead missing; Providers row tabs match 12 only; rows without page links.
