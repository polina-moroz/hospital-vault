# AI chat: working notes, 2026-12-08

Sources: Drive folder "AI chatbot и гардрейлы" (index, email texts, lawyer's Sample Guardrails, Breaking Guardrails Examples, EH0122 report, chat mockups of 11.05), hospital daily 08.12 (Fathom). Applied to [08-ai-chat](../../../hospital_ba/live/pages/08-ai-chat.md), 07-booking (BOOK-FORM-04), 00-shared (SH-SRV-06), mvp-scope (phase 2 row) in hospital_ba, branch pages-05-10.

## What went into the requirements and from where

| Rule | Source |
|---|---|
| CHAT-ENT-01: Terms + Privacy Policy before first message | Lawyer 11.05 (click-wrap before any active use, guests too); daily 08.12 ("дві галки") |
| CHAT-ENT-02: acceptance record kept after session ends, with versions | Lawyer 11.05 (tracking acceptance records important); daily 08.12: backend log with time, metadata, ToS version, not a cookie. Previous text deleted the guest record at session end, which defeats the record's purpose |
| CHAT-ENT-07: accept once, chat or booking | Daily 08.12 (BA: at least once, chat or booking) |
| BOOK-FORM-04: Terms on booking form too | Lawyer 11.05 (ToS + Privacy for bookings); HD-1246 was on hold, unblocked at the daily |
| BOOK-FORM wording question | Lawyer 26.06 gave a short and a longer wording; choice is business |
| SH-SRV-06: legal texts edited in admin, versioned | Daily 08.12: backend lead proposes Django Flatpages + WYSIWYG, frontend reads from there; client has not supplied texts yet |
| CHAT-SAFE-01..12 | Lawyer's Sample Guardrails (26.05): role, RHPA controlled acts (diagnosis, drug direction, triage, report interpretation, psychotherapy, procedures), input classes, output bans, boundary marker, templates A-L |
| CHAT-EMG-05: crisis answer | Sample template G |
| CHAT-EMG-03: no pop-up | Client 12.05 "remove the emergency pop up" |
| CHAT-NFR-04: adversarial set before release | Lawyer 26.05 methodology: Generator vs Challenger, attack categories, pass/fail set by client, automate if possible |
| Phase 2: compliance record per answer, risky message flagging | Daily 08.12: PM records it in WBS phase 2. Sample section 6 lists the tags (intent_category, pii_detected, template_used, ...) |
| Booking in chat: "to confirm" removed | Client confirmed 07.12 that booking happens inside the chat |
| Open question: find by name / place in message | Daily 08.12: chat does not search by doctor name today; team expects users to do it |

## Not put into requirements (decisions, tech, history)

- Model: Claude on AWS Bedrock since 02.04 (OpenAI API not HIPAA). Haiku for guests / Sonnet for registered was proposed 09.04; no recorded answer. Temperature 0.2 (13.05).
- PHI and BAA: 11.05 summary says chats are PHI and BAAs with AWS and Anthropic are mandatory. Lawyer 26.06 says BAAs are not needed at this stage (Hospital.com is not a custodian or agent under PHIPA); identifiable user + symptoms is likely PHI. 26.06 is the later position. Worth confirming which one the client follows.
- Retention: lawyer 26.06: no fixed periods in the Privacy Policy; staged deletion; disputes 1-2 years, system logs 30-90 days, anonymise for longer retention. Team proposes periods, lawyer checks they are defensible.
- Breach response plan before launch, PHIPA timing ("earliest reasonable opportunity").
- Emails: no PHI (reason for visit) in email bodies.
- Lawyer's footer banner text (26.06) is site-wide, not chat. Not yet placed in 00-shared; the footer disclaimer is an open item for the shared page.
- Claude API rate limits must be checked before launch (24-26.06).
- Phase 2 tags from the sample: intent_category, pii_detected, third_party_data, restricted_mode_used, template_used, escalation_shown, hard_stop_avoided, interpretation_ceiling_applied, clinician_proxy_blocked, decision_framework_blocked, best_by_outcome_blocked, yes_no_trap_blocked.
- Sample "hard block" of identifiers (health card number, MRN, accession IDs, full DOB, full address) vs soft warn (names): went in as CHAT-SAFE-11 notice + open question on block vs reminder.
- Templates A-L verbatim are in the sample docx; they are the lawyer's draft, not approved wording, so the requirement says "approved answer" and the wording is an open question.
- Backend owner of the chat: backend lead (daily 08.12). Tasks: prompt rework, compliance tags. QA tests chat tiers and 911 now.

## For the client question list

Already in WBS tab: 16, 17, 18, 19, 20, 21. New from this pass: crisis line, acceptance record retention, drug interactions, identifier handling, who runs adversarial testing and client access to instructions, phase 2 compliance logging OK, chat search by name and by place, one or two checkboxes, booking consent wording.

## Links

- Drive folder: https://drive.google.com/drive/folders/1qUiU-_yrs6FPg4vcb62mbbHQRfSNENar
- Index: https://docs.google.com/document/d/1AJ9QV8rVveKYemx2OcNVRCgmTgHFZcXL0ldmpr8J4ls/edit
- Email texts: https://docs.google.com/document/d/1SDdIsSfbGXJIzJBUS2AGiMS-5h9-tbqsCjbVzRJnKGU/edit
- Sample Guardrails (lawyer, 26.05): https://docs.google.com/document/d/1sfYso5MrCKQ4Z0koVf4eXBRG8IlhJcNC/edit
- Breaking Guardrails Examples: https://drive.google.com/file/d/1qL2DnvKeaT0CHKAN5850RHkpQLRAERkJ/view
- EH0122 AI Chatbots in Health Care: https://drive.google.com/file/d/1ZjgVg8X-x7cE9XVFAwGlLiKmDBXEBg9g/view
- Chat mockups 11.05: https://drive.google.com/file/d/1C1ub3ueIdzefN4ycQ9O-6JS7M_cyIygI/view (notes), https://drive.google.com/file/d/11CUbNK580tOQoJk_SJvRj0_fPoXWXb7K/view (final)
- Daily 08.12: https://fathom.video/calls/927137968 (ToS from 19:00, compliance tags 28:00, chat 36:00, booking and name search in chat 53:00)
