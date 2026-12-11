# Cabinets 2026-12-11: working notes

Source: as-built read of the frontend and backend, branch stage, for pages 12-provider-cabinet and 13-clinic-cabinet in the requirements repo.

## As built

- Roles: patient, provider, facilitator. No clinic role, no clinic account. A clinic is a data object linked to providers (Affiliation).
- Provider tabs by tier: Free, scraped and payment hold get account and my_clinics only. Enhanced and custom get overview, calendar, portal, leads, my_clinics, account.
- Appointment model, one for bookings and requests: status pending, confirmed, cancelled. No declined, completed or rescheduled.
- Booking mode values: calendar (default), request_only, disabled.
- Provider confirm: pending to confirmed. Provider decline: pending to cancelled with a decline email (backend only, not in the UI). Provider cancel: refused within 24 hours of the start (hardcoded).
- Cancellation window: provider setting, 0 to 168 hours, default 24, snapshotted per booking. Backend only, not in the UI.
- Schedule: per clinic working days, hours, slot length (UI 15/20/30/45/60/90, backend 15 to 480), time zone. No breaks, days off or vacations.
- Profile edits: per-field admin review; the avatar applies at once.
- Billing: Stripe subscription, statuses failed, paid, pending, canceled, scheduled, canceling scheduled; dunning grace 5 business days; renewal reminder 30 days before; payment hold ranks the provider last and greys the profile.
- Pay-per-lead: Enhanced only with an active card; Twilio number; click $1, call $5 (over 30 seconds), booking $15; monthly Stripe invoice on the 1st.
- Requests to unclaimed profiles: not possible today (tier_restricted). Appointments are not in the Django admin.

## For development: discrepancies with the requirements

- Free claimed doctors do not receive requests today; requirements give them requests (PCAB-APT-05, BOOK-ENT-05).
- Booking mode disabled exists; requirements remove it (PCAB-SCH-03).
- Calendar mode without a connected calendar downgrades the booking to pending; requirements confirm it (SR-CARD-04, PCAB-CAL-02).
- Decline is not wired in the UI; the cabinet Cancel calls the cancel action, so the patient gets a cancellation email, not a decline email.
- Cancellation window is not in the UI.
- The scheduling UI tag "Pending admin review" reads a field the backend does not return; it never shows.
- Lead invoice emails link to /dashboard/leads; subscription emails link to /settings/payment/ and /dashboard. The cabinet routes are /provider/leads and /provider/account.
- Backend accepts provider edits of conditions, visit reasons, education, memberships, awards, languages, gender, NPI and insurances; the UI has no form for them.
- Reschedule is not built.
- Clinic cabinet, care team, preferred provider on a request: not built.

## Decisions taken for the pages

- Where the code matches the business logic, the page describes the code: tabs, profile review, locations, schedule, statuses, billing.
- The doctor and the clinic have separate cabinets; the clinic receives requests only, with an optional preferred provider; a request only changes status.
- Pay-per-lead and lead invoices are left to phase 2 (feature list 11.6).

## Admin, notifications, directory data (pages 14, 15, 16)

As built, for development:
- Admin is Django admin (Unfold) with roles super_admin ("Admin") and manager; super-admin-only models: plans, subscriptions, cards, billing addresses, invoices, invoice lines, chat access logs.
- Config variables table in the admin has no consumer; the guest chat limit and the legal texts are not admin settings today (ADM-SET-01 is a change).
- Clinic approval is a checkbox only, no action, no email.
- Requests to unclaimed profiles cannot be sent today, so they are not leads (ADM-LEAD-03 is new).
- Provider applications send no admin email; facilitator applications do.
- Admin user delete is a hard delete; self deletion anonymises.
- Removal requests: provider self deletion and an anonymous removal form for scraped profiles exist; requirements route unclaimed-profile requests through "Request edit" (DOC-ACT-02).
- Emails with broken links: /dashboard, /dashboard/leads, /settings/payment/ (blocked for providers), /success/{code}. NTF-GEN-02 covers it.
- No outbound SMS except the claim code; no notification bell.
- Email sending has one worker and no retries; a failed email is lost.
- No NPPES or CMS matching exists; NPI is only used to merge duplicates. DATA-SRC-01 is a change.
- No rule hides collected Canadian doctors; DATA-SRC-02 is a change.
- Public search lists unapproved and scraped providers.
- Merged profile keeps the longest "about", which can be the scraped third-party text; requirement says AI summary only (DATA-PRF-02).
- Merged rating takes the highest-priority source, not an average (mvp-scope says average).
- Scrapers run by hand, last runs May to October 2026; refresh adds and updates, never deletes; claimed profiles are protected.
