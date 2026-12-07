# Working notes: 07 Booking and 08 AI chat

Not a requirement. Source and label evidence per rule. Code paths are relative to the scratchpad `code/` folder (stage code, read-only). "Unverified" = label set from WBS status or SRS, not confirmed in code.

Abbreviations: BE = `backend/web_app/apps`, FE = `frontend/src`, AI = `ai-service/app`. SRS = SRS v2.4 (`srs24.txt`). Figma sections per `figma/inventory.md`.

## Format decisions

- WBS rows without an HSP code (Jira rows "already existed, recheck" under the Booking and AI Health Assistant epics) are put on the label line under the QA story of the epic (HSP0119 for booking, HSP0107 for chat) with their task name and HD key.
- WBS task name "Check: guardrails: no diagnosis, no prescriptions (RHPA)" contains an em-dash; written as "Check: guardrails, no diagnosis, no prescriptions (RHPA)".
- WBS row HSP0163 "BA: agree with the client what we do with the chat" carries HD-352 (HIPAA research, Hold). Not put on rules: rules cite the story HSP0163, not that row.
- Sigma finding texts are not available locally; only WBS task titles. Rules from Sigma fixes are the observable rule implied by the title.
- Facilitator CTA and international clinics: out of scope, per mvp-scope (Global Care phase 2; call 2026-11-27 "facilitator part follows Global Care").
- Care journeys: phase 2 per mvp-scope and call 2026-12-04 18:22. Care-journey parts of the Booking frames ("Journey · ...", "Back to journey", "Open assessment", reminder management, file sharing hint card) are not specified.
- Mockup person names are never written.
- Dev standards: rules touching sign-in limits, consent records, audit and guest code attempts (BOOK-GST-04, CHAT-ENT-02, CHAT-GST-03, CHAT-HIST-04) should reference DF standards (DF-OWASP / DF-BF) by number once the project standards page exists. No project standards page found for hospital.com; not referenced.

## 07 Booking

| Rule | Source | Label evidence |
|---|---|---|
| BOOK-ENT-01 | SRS FR-PROF-10; 03 SR-CARD-04/05/09; mvp-scope "who gets online booking" not decided | BE `user/services/booking_eligibility.py` `_blocking_reason`, `user/models.py` `can_accept_bookings` = Enhanced and approved |
| BOOK-ENT-02 | mvp-scope "Clinics have no booking at launch"; call sources line 137 (US clinics: no booking on day 1) | Stage has clinic booking: FE `features/find-local-care/clinics/components/profile/ClinicBooking*`; BE `create_booking` accepts a clinic. Hence [change]. Note: "clinic" here = clinic profile as bookable entity; a doctor's location (branch) stays bookable (BOOK-ENT-03). |
| BOOK-ENT-03 | SRS FR-PAT-01, FR-PAT-03, FR-PROF-10 | BE `create_booking(... clinic_id)`, `_has_working_days(provider, schedule, clinic)`. FE location picker not checked: unverified |
| BOOK-ENT-04 | WBS row 206 HD-951 (К выполнению) | Unverified, open bug on stage |
| BOOK-SLOT-01 | Figma "Providers Details" frames 3-4, mobile sheet, "03 · Booking" frame 01; links 05 DOC-BOOK-02..05, 07, 09 (drafted in parallel; profile layout rules live there) | Visit type absent on stage (BE `user/models.py` Appointment has no visit type; FE `features/patient-booking` has no in-person/video); stage horizon 30 days (`compute_available_dates(days_ahead=30)`): [change] |
| BOOK-SLOT-02 | SRS FR-PROF-10; WBS HD-1003 | BE `_assert_no_overlap`, "Cannot book an appointment in the past" |
| BOOK-SLOT-03 | Figma booking frame "Available times · <city> local time"; WBS HD-1030 | FE `features/patient-booking/components/BookingSlotPicker.tsx` `formatTimeZoneLabel` |
| BOOK-SLOT-04 | SRS FR-PROF-10 | BE `_SLOT_TAKEN_MESSAGE` on IntegrityError / overlap |
| BOOK-REQ-01 | SRS FR-PROF-10 ("Pending"), US-R-04; request card itself is 05 DOC-BOOK-06 | BE `confirm_appointment`, `decline_appointment`, `_send_provider_decision_email`. Stage request mode (`ProviderSchedule.BookingMode.REQUEST_ONLY`) shows slots (HD-1031); design request card has none: open question BOOK-REQ |
| BOOK-REQ-02 | WBS HD-1027 | Unverified (Ready for testing) |
| BOOK-FORM-01 | SRS FR-PROF-10 (name, email, phone, reason) | FE `features/patient-booking/components/BookingFormFields.tsx` ("Reason for Visit *", phone required, email required for guests) |
| BOOK-FORM-02 | | Same file: email `disabled={key === "email" && isAuthenticated}`; BE `create_booking` uses account email |
| BOOK-FORM-03 | SRS FR-PAT-03 (branch read-only on form) | Unverified for FE (form header) |
| BOOK-FORM-04 | SRS FR-PAT-02, FR-PAT-03, open item 933 | FE `BookingFormFields.tsx` checkbox "I agree to the Privacy Policy" |
| BOOK-FORM-05 | Figma "03 · Booking / 01 Choose & review" | [new] |
| BOOK-GST-01 | SRS FR-PAT-02, US-G-04 | BE `create_guest_booking` |
| BOOK-GST-02 | SRS FR-PAT-02 ("email and phone verification") | BE `create_guest_booking` emails a code; `verify_guest_booking`; FE `GuestOtpModal.tsx` ("Verify & Confirm", 6-digit code). Phone not verified on stage: open question |
| BOOK-GST-03 | | BE `cache.delete(cache_key)` after success (single use); `_GUEST_VERIFY_TTL = 600` (10 minutes) |
| BOOK-GST-04 | Sigma N-03, HD-1227 | BE `verify_guest_booking` has no attempt limit; code from `randint(100000, 999999)` |
| BOOK-CNF-01 | SRS FR-PROF-10, US-R-04 | BE `create_booking` status CONFIRMED vs PENDING by booking mode; guest booking PENDING until verified |
| BOOK-CNF-02 | | FE `BookingConfirmationModal.tsx` ("Appointment booked" / "Request submitted", "The provider will confirm your appointment soon.") |
| BOOK-CNF-03 | Figma "03 · Booking / 02 Confirmation" | [new] |
| BOOK-CNF-04 | SRS FR-NOTIF-01, 02, 09 | BE `_send_booking_emails` |
| BOOK-CNF-05 | SRS FR-PAT-08, FR-NOTIF-09 | BE `cancellation_policy_context` (cancellation_deadline in email context), guest `cancellation_token` link |
| BOOK-CNF-06 | SRS FR-NOTIF-03; Figma confirmation "1 day before" | BE `user/tasks.py` `scan_due_appointment_reminders` (confirmed, within 24 h, not yet sent) |
| BOOK-CNF-07 | Sigma E-18, HD-1241 | Stage puts `message` into emails/calendar per finding. "Provider sees it in the cabinet" is an assumption: confirm with the fix owner |
| BOOK-CNF-08 | 00 SH-HDR-04; call 2026-12-04 29:08 | FE route `app/[locale]/(patient-pages)/booked-appointments`, messages "My Booked Appointments" |
| BOOK-CNL-01 | SRS FR-PAT-05 | BE `_check_cancellation_window` used in `cancel_booking`, `cancel_guest_booking` |
| BOOK-CNL-02 | SRS FR-PAT-06; Sigma D-01 (CR-24 not in main) | Stage window is per provider schedule (`cancellation_window_hours` on schedule, default 24, max 168, `user/constants.py`), not global: [fix D-01] |
| BOOK-CNL-03 | SRS FR-PAT-07 (text "This appointment can no longer be cancelled online. Please call the clinic directly" + phone; not in design, so meaning only) | BE `cancellation_blocked_reason`; FE message not checked: unverified wording |
| BOOK-CNL-04 | WBS HD-983 | FE messages `GuestCancelBooking` ("Cancel this appointment?", "Your appointment has been cancelled. The clinic has been notified."), `CancelAppointmentModal` |
| BOOK-CNL-05 | SRS FR-PAT-09, FR-NOTIF-10 | BE `_mark_cancelled`, `_try_delete_calendar_event`, `_send_cancellation_emails` |
| BOOK-CNL-06 | WBS HD-982 | Unverified (QA Dev) |
| BOOK-CNL-07 | | BE "Booking is already cancelled", "Cancellation link has expired: appointment date has passed" |
| BOOK-REL-01 | Sigma E-10, HD-1234 | Open |
| BOOK-REL-02 | Sigma E-11, HD-1123 | BE `_lock_provider` inside guest booking transaction |
| BOOK-REL-03 | Sigma N-15, HD-1235 | BE calendar event creation inside the locked flow per finding |
| BOOK-REL-04 | Sigma E-25, HD-1236 | Open |

Open-question sources: who gets booking (call 2026-12-04 20:00); doctor-clinic link (mvp-scope Not decided; SRS FR-PROV-23 TBD); video visit (call 2026-12-01 11:56); ToS on booking form (Sigma D-24, HD-1246; SRS US-R-04 says ToS and Privacy); default window 24 h (SRS FR-PAT-05 TBD); SMS (mvp-scope Notifications "Email and SMS", SRS FR-NOTIF-08 email only); "Message" button (Figma profile header, no source).

## 08 AI chat

| Rule | Source | Label evidence |
|---|---|---|
| CHAT-ENT-01 | SRS FR-AUTH-08, FR-CHAT-14; Sigma D-02 | No ToS gate in FE `features/chat/` (only `ConsentModal.tsx` for history consent): [fix D-02] |
| CHAT-ENT-02 | SRS FR-AUTH-08 (record fields, retention, append-only) | No ToS record on stage per D-02 |
| CHAT-ENT-03 | SRS FR-AUTH-08 (ToS version identifier) | Version re-prompt for ToS not found: [new]. Stage has `CURRENT_CONSENT_VERSION` for history consent only (BE `chat/models.py`) |
| CHAT-ENT-04 | 01 HOME-HERO-02 | Unverified interplay; [new] because ToS gate is new |
| CHAT-ENT-05 | WBS row 61 (no Sigma code, no HD key) | FE `ConsentModal.tsx` guest variant "Before you send your first message" gates sending |
| CHAT-ENT-06 | SRS FR-CHAT-11 (explicit opt-in) | FE `ConsentModal.tsx` ("Session-only mode", "I consent to having my chat history stored ... separate from the general Terms of Service"); BE `ChatConsentRecord` |
| CHAT-GST-01 | SRS FR-CHAT-14, US-G-05; Sigma D-04 | FE `features/chat/hooks/useGuestLimit.ts` "Limit enforcement is currently disabled."; `GuestLimitModal.tsx` text "You've used all 5 free messages" / "Create a free account" / "Already have an account? Sign in" |
| CHAT-GST-02 | SRS FR-CHAT-14 (configurable by Super Admin), FR-PAT-06; Sigma D-05 | No admin setting found; limit hard-coded `GUEST_MESSAGE_LIMIT = 5` in FE |
| CHAT-GST-03 | Sigma N-07, HD-1248; SRS FR-CHAT-14 (session bound to browser, IP, device: mechanics, kept out of page) | BE `chat/services.py` guest token lifetime `GUEST_TOKEN_TTL_SECONDS` default 15 days (`config/settings.py`) |
| CHAT-GST-04 | SRS FR-CHAT-14 (3 h default, TBD) | Stage guest session lasts 15 days: [new] |
| CHAT-GST-05 | SRS FR-CHAT-11, FR-CHAT-14; Sigma E-19, HD-1242 | BE `chat/tasks.py` `cleanup_guest_chats` uses `GUEST_HISTORY_RETENTION_DAYS` default 30 |
| CHAT-GST-06 | SRS FR-CHAT-17 (post-MVP) | No transfer found on stage; unverified |
| CHAT-LAY-01 | Figma "02 · New chat" desktop | Stage: placeholder "Describe symptoms or ask a question…", sidebar "Chats", no "Search chats", no "Back to Main website" (FE `messages/en.json` Chat): [change] |
| CHAT-LAY-02 | Figma composer disclaimer; SRS FR-CHAT-04 (text "This is general health information only. Please consult a licensed healthcare professional.", legal TBD item 925) | Stage text "For informational purposes only. Not a substitute for professional medical advice.": [change] |
| CHAT-LAY-03, 04 | Figma "01 / Getting started" | [new] |
| CHAT-LAY-05 | Figma sidebar "Search chats" | Not on stage |
| CHAT-LAY-06 | Figma guest chip; Figma Booking 02 signed-in sidebar | [change]: stage sidebar has no Appointments/Bookmarks items |
| CHAT-LAY-07 | SRS FR-CHAT-12, US-R-02 | FE messages Chat.sidebar pin/rename/delete, deleteConfirm "This action cannot be undone." |
| CHAT-LAY-08 | WBS HD-992 (Ready for testing - prod) | Unverified |
| CHAT-LAY-09 | Figma right cluster mobile "Chat", "Chat - Menu" | [new] |
| CHAT-LAY-10, 11 | Figma "Navigation" Homepage-ai-search-result / -hiden; 00 SH-HDR-02 | [new]; expand behaviour is inferred from the expand icon: in "To confirm" |
| CHAT-LAY-12 | WBS HD-1065, HD-1061, HD-1067 | Unverified; "can send again" not checked in FE |
| CHAT-ANS-01..03 | SRS FR-CHAT-00, FR-CHAT-06a | AI `core/services/agent/prompts.py` (scope and refusal rules); WBS HSP0107 check rows |
| CHAT-ANS-04, 05 | SRS FR-CHAT-03 (a)-(c) | AI prompts branches; unverified behaviour (QA check pending) |
| CHAT-ANS-06 | SRS FR-CHAT-06 | Prompt-level; unverified |
| CHAT-ANS-07 | SRS FR-CHAT-03 fallback | Unverified |
| CHAT-ANS-08 | SRS FR-CHAT-15 | Unverified |
| CHAT-ANS-09 | SRS FR-CHAT-04 (no emoji, paraphrased reminders) | Unverified |
| CHAT-ANS-10 | SRS FR-CHAT-13 (b), (c) | FE `ChatMessage.tsx` copy/thumbs, messages Chat.reactions, Chat.feedback (reasons list); persistence of the mark unverified |
| CHAT-ANS-11 | Sigma D-38 (no source text) | Not on stage |
| CHAT-EMG-01..02 | SRS FR-CHAT-02, US-G-02 | AI `prompts.py` "Branch 1: Emergency detection", "Tell them to call 911 immediately (local emergency number if outside US/Canada)"; prompt also keeps 988 as a number (not put in page) |
| CHAT-EMG-03 | WBS HD-842 | FE `ChatMessage.tsx` `isEmergency` red style |
| CHAT-EMG-04 | | AI `prompts.py` "a direct provider search is NOT a symptom report ... must NOT be routed through emergency detection"; remembered history never escalates |
| CHAT-PRV-01 | SRS FR-CHAT-07 (max 5), FR-CHAT-09 (same message block); Figma results panel | Stage cards are a separate block (FE `ProviderCard.tsx`); [change]. Cap of 5 not checked in AI tools: unverified |
| CHAT-PRV-02 | SRS FR-CHAT-09, FR-CHAT-09b; Figma card; WBS HD-1059 | Stage card has "Approved Provider" chip; tags/date chips missing: [change] |
| CHAT-PRV-03 | Figma card date chips, "More >" | [new] |
| CHAT-PRV-04 | SRS FR-CHAT-09 | FE `ProviderModal.tsx` links to profile |
| CHAT-PRV-05 | SRS FR-CHAT-07; 03 SR-LIST open question order | BE `user/constants.py` `PROVIDER_TIER_RANK` (enhanced 0, claimed free 1, scraped 2) |
| CHAT-PRV-06 | 01 HOME-HERO-04 | [new] as on Home page |
| CHAT-PRV-07 | SRS FR-CHAT-03 location fallback (then facilitator: out of MVP) | Unverified |
| CHAT-PRV-08 | SRS US-G-07 | Unverified |
| CHAT-PRV-09 | 00 SH-GEO-02 | Sigma D-07 open in another story |
| CHAT-PRV-10 | Figma "Navigation" Homepage-ai-search-result | [new] |
| CHAT-BOOK-01..05 | Figma "03 · Booking / Choose & confirm"; call 2026-12-04 19:39 (stay in chat); mvp-scope "booking from the doctor card inside the chat" | Stage: chat card popup "Book Appointment" opens the profile with booking (FE `features/chat/components/ProviderModal.tsx`, `providerBookingPath`): [new]. CHAT-BOOK-01 "choosing a day opens the step" is inferred from design (chips on card + separate booking frame) |
| CHAT-HIST-01 | SRS FR-CHAT-11, FR-CHAT-12, US-R-02 | BE `chat/models.py` Chat, Memories; FE `useChatHistory.ts` |
| CHAT-HIST-02 | SRS FR-CHAT-12 | |
| CHAT-HIST-03 | SRS FR-CHAT-11 (Canada region for CA users, USA region for US users) | Unverified (infrastructure) |
| CHAT-HIST-04 | SRS FR-CHAT-11; Sigma E-17, NFR-4.3e, HD-1240 | BE `chat/models.py` `ChatAuditLog` exists, incomplete per finding |
| CHAT-HIST-05 | SRS FR-CHAT-13 (admin sees counts and comment only) | BE `ChatMessageFeedback`, `chat/admin.py`; unverified display |
| CHAT-NFR-01 | SRS 4.1 ("streaming begins within 5 seconds, full response within 10 seconds"); Sigma D-17, NFR-4.1d | Stage answers not streamed per D-17; FE `TypingIndicator.tsx` |
| CHAT-NFR-02 | SRS 4.1 ("Loading indicator if > 10 seconds") | FE `TypingIndicator.tsx` |
| CHAT-NFR-03 | Sigma D-35 (CR-43), HD-1062 | Not on stage |

Open-question sources: guest limit 5 vs 10 (SRS 1.x line "default: 10 messages" vs FR-CHAT-14 "default 5"; Sigma D-05); session period 3 h (SRS FR-CHAT-14 TBD); static shortcuts (SRS FR-CHAT-13 (a) vs Figma composer without them); "View all providers" vs SRS FR-CHAT-10 no directory redirect; other states (WBS HD-932); home search target (mvp-scope Not decided; call 2026-12-04 07:42); retention of chats (SRS open item 931).
