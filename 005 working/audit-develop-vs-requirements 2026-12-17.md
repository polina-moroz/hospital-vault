# Audit: develop vs requirements, 2026-12-17

Working note. Requirements: hospital_ba main after PR #34. Code: hospitalcom_backend develop 68cef00, hospitalcom_frontend develop 07da223. Pages 08 (AI chat) and 17 (Global Care) not audited. Counts are approximate; display rules were sampled.

| Pages | Rules | Covered | Partial | Missing | Contradicts |
|---|---|---|---|---|---|
| 00, 01, 02, 03, 16 | ~118 | ~74 | 9 | 8 | 3 (+24 not judged) |
| 04, 05, 06, 12, 13 | ~145 | ~70 | ~20 | ~40 | ~12 |
| 07, 09, 10, 15 | ~140 | ~82 | ~22 | ~42 | ~4, plus 9 off-list emails |
| 11, 14, PCAB-HOME-04 | ~22 | ~4 | 6 | 13 | 2 |

## 1. Code contradicts the requirements

| Rule | Requirement | Code | Evidence |
|---|---|---|---|
| SR-LIST-15, mvp-scope | Rank by plan only; pay-per-lead phase 2 | Enhanced with pay-per-lead switched on ranks above everything (boost before tier rank) | BE `apps/user/constants.py` PROVIDER_BOOST_RANK; `provider_search_index.py` index_order |
| SR-LIST-11/12/22 | Clinics in the results list | FE results page calls the doctors-only endpoint; clinic cards only in Find Care carousel and Saved. BE mixed `/user/search/` unused | FE `shared/constants/endpoints.ts` GET_PROVIDERS, `useProviderSearch.ts`, `ProviderResultsList.tsx` |
| SR-CARD-05 | Unclaimed and free claimed show Request appointment | They show View profile (only bookable providers get the button); unclaimed doctor card shows the phone | FE `ProviderResultCard.tsx`; BE `booking_eligibility.py` |
| SR-CARD-09 | Paid, online booking, no hours: Request form | View profile | `booking_eligibility.py` no_working_days |
| PCAB-APT-05, BOOK-ENT-05, BOOK-REQ-03 | Free and unclaimed doctors receive requests | Free / unclaimed doctor is tier_restricted, cannot be requested | `booking_eligibility.py`, `booking.py` create_booking |
| DATA-SRC-02 | Ontario shows collected clinics and collected doctors | Default `LAUNCH_REGION_SIGNED_UP_DOCTORS_ONLY=CA` hides collected doctors in Canada | BE `config/settings.py` ~712, `launch_region.py` |
| PCAB-ACC-02 | Doctor profile change public once saved | Most fields go to ProfileEditRequest, admin approval | `services/profile_edit.py` |
| PROV-CLM-07 | Doctor claim by SMS code approved at once | Only email-domain path approves; SMS leaves unapproved | `provider_claim.py` complete_claim |
| PCAB-TAB-01/02 | All tabs on every plan, Free sees upgrade offers | Free: account and my_clinics only | BE `constants.py` tabs; FE `provider/layout.tsx` |
| PCAB-HOME-04 | Six numbers, 30 days with change | Lead overview: total leads, visits, calls, bookings | FE `provider/overview/utils.ts`; BE `ProviderLeadsOverviewView` |
| PROV-PLAN-01/02 | Free and Enhanced only, listed items | Third plan Growth Partner / Custom; features list promises Verified badge, photos/video/tour, 10 profiles, pay-per-lead | FE `messages/en.json` pricing; BE Tier.CUSTOM |
| ANL-CALL-01 | Tracking number for every paid doctor and clinic | Only via pay-per-lead switch, doctors only, released when switched off | `lead_views.py` PayPerLeadView, `tracking_number.py`, `release_due_tracking_numbers` |
| ANL-EVT-07, mvp-scope | Lead once per person/provider/30 days; not billed | Click lead per 24h; booking leads not deduplicated; leads priced and invoiced | `tasks.track_click_task`, `services/leads.py`, `payments/lead_billing.py` |
| BOOK-CNL-02 | One platform-wide cancellation window | Per provider, default 24h, max 168h | `booking.py`, `ProviderSchedule` |
| DOC-BOOK-02 | Book up to 60 days ahead | 90 days | `offered_slots.py` MAX_DAYS_AHEAD |
| AUTH-RST-02..10 | 6-digit code, then new password, attempt limit | Email link with 10-digit code signs in at once, no new password step, no attempt counter | `core/utils.py`, `authentication/views.py` ForgotPasswordView |
| AUTH-LOCK-01 | Lock the account after 5 failures | Lock per IP and email pair | `authentication/serializers.py` |
| Sign-up without address (interim) | Allowed | FE requires a clinic or a new clinic with address | FE `ProviderRegistrationForm.tsx`, `NewClinicPanel.tsx` |
| NTF-LIST-01 "no others" | Only listed emails | Extra: password set, sign-in with reset code, facilitator approved/rejected, profile edit reviewed, lead invoice and invoice failed, unattributed call to admins, clinic change request to admins, downgraded to Free | see agent report |

## 2. Missing in code (main blocks)

- Clinic plan: no tier, subscription, Subscription or Calendar tab; clinic ranks claimed/unclaimed only; card subscribe blocked for clinics (`clinic_search_index.py`, `payments/views.py`, `CLINIC_DASHBOARD_TABS`).
- Clinic online booking with slots (BOOK-ENT-02, CLN-SIDE-01/07).
- Clinic cabinet in FE; clinic claim and Request edit buttons are stubs (`ClinicClaimCard.tsx`); no clinic role in sign-up; "Is this your profile?" lookup not called.
- Clinic profile editing, clinic photo.
- Suggest up to three times (BOOK-CNL-11), patient and provider reschedule (BOOK-CNL-08/09/10).
- Request form fields: weekdays, time of day, video.
- Reviews: no patient reviews, replies, reports (ACC-REV, PCAB-REV); FE button disabled.
- Link requests between doctors and clinics with approval; clinic creates an unclaimed doctor; leaving a clinic declines requests and notifies.
- Analytics: no events on develop; FE sends nothing; no UTM anywhere; PR #600/#618 not merged and lack booking interest, per-provider table, chat counts; #618 has chat_visits.
- Admin: per-provider table with CSV; request lead type; requests to unclaimed clinics not in the lead list.
- Calls: no start time; Twilio statuses not mapped to the four.
- Med spa clinics only; DATA-SRC-02 clinic field filter (phone, postal code, website); SR-LIST-21 FE ignores available_filters, Video switch shown in Ontario.
- Cookie notice, server error page, Quebec coverage page.
- Notification switches, data export (ACC-NTF, ACC-PRV-02).
- Time off, several ranges per day (PCAB-SCH).
- Emails: link request/approved/declined, doctor left, removed from team, payment confirmation, profile on hold, new times, review reported.

## 3. Covered and worth noting

- Clinics first for dental, optometry, physio in BE mixed search.
- Doctor plan rank paid, free, collected, hold.
- Call lead after 30 seconds.
- Clinic claim approves both paths; clinic requests with preferred doctor; unclaimed clinic request to admin.
- Profile photo JPG/PNG 5 MB; renewal reminder 30 days.
- Ontario clinic adds only self-signed-up doctors.
