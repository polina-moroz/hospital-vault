# Hospital.com: provider and clinic portals, design brief

For the design team. Phase 1 (MVP). Describes the flows, screens and states to design for doctors and clinics: from sign-up and claim to the portals and handling patients. Behaviour only; layout and visual decisions are the designer's.

Live product (current design, for reference): stage environment, access given separately. Approved Figma: "HLTHNC_upd-13-oct", page "Ui Screens".

## How to use this file with an AI assistant

Give the assistant this file as context and ask for one flow or one screen at a time. Every screen listed in "Screens and states" needs each state in its row. Items marked **Phase 2** are not designed now. Items under "Open questions" are designed with the stated default and a comment in Figma.

---

## 1. Users

| User | Who | Account |
|---|---|---|
| Guest | Visitor not signed in | none |
| Patient | Person looking for care | patient account |
| Provider (doctor) | Private doctor | provider account |
| Clinic | Any practice with a place: clinic, dental office, med spa, physiotherapy, optometry | clinic account, separate from its doctors |
| Admin | Hospital.com team | standard admin panel, **no design needed** |
| Facilitator | Medical tourism coordinator | **Phase 2** |

A doctor and a clinic are separate users with separate sign-up and separate portals. Their logic is similar; the differences are in section 7.

## 2. Profiles that exist before anyone signs up

- The directory already holds doctor and clinic profiles built from public data ("unclaimed profiles"). Nobody stands behind them.
- An unclaimed profile has: name, address, phone, website, specialties, insurances, rating and an AI review summary. No photo, no email shown, no slots.
- On an unclaimed profile:
  - **Claim this profile** (the owner takes it over, section 3.2).
  - **Request edit** (correct or remove the profile; the person proves ownership by a code, section 3.3). There is no "Delete" button.
  - **Show phone number** (reveals the phone; the click is counted).
  - **Request appointment** (the request goes to the Hospital.com admin, not to the doctor or clinic; section 5.4).
- A claimed profile shows none of Claim, Request edit.

## 3. Sign-up and claim

### 3.1 Sign-up from "Sign up" or a landing page

1. **Choose account type:** Patient, Doctor or Clinic. (The current design has only User | Provider; a choice of three is needed.)
2. **Enter details.** Doctor: the fields of the current provider sign-up. Clinic: the same, plus the clinic name and address.
3. **Match check.** When the phone or email matches an existing profile, the person sees a card of that profile (photo or initials, name, specialty or type, address) with the question **"Is this you?"**:
   - **Yes, this is me** → verification (3.4) → sign-up continues with the profile's data filled in.
   - **No** → sign-up continues as a new profile.
   - Several matches: list of cards, pick one or "None of these".
4. **Plan step (doctor):** pay for Enhanced by card now, or skip and start on Free.
5. **Submitted** screen: the application is under review; an email comes when it is approved.
6. Email confirmation link.

### 3.2 Claim from a profile page

1. Unclaimed profile → **Claim this profile**.
2. Verification (3.4).
3. Sign-up form with the profile's data filled in (3.1 from step 2, without the match check).

### 3.3 Request edit

1. Unclaimed profile → **Request edit**.
2. Verification (3.4).
3. Form: what is wrong, the correct value, or a request to remove the profile.
4. Sent screen. The admin handles it.

### 3.4 Verification (claim and Request edit)

- A code is sent to the **phone** or the **email** on the profile; the person picks one, enters the code.
- Correct code → the profile is theirs.
- States: choose channel; code sent; wrong code; code expired + resend; no phone or email on the profile (that channel is not offered; if none, "Contact us").
- No documents, no licence check in the MVP (**Phase 2**).

### States to design for sign-up and claim

| Screen | States |
|---|---|
| Account type choice | Patient / Doctor / Clinic selected |
| Sign-up form | empty, filled, field errors, email already used |
| Is this you? | one match, several matches, none |
| Verification | channel choice, code entry, wrong code, expired, resent |
| Plan step | pay now, skip |
| Submitted | under review |
| Request edit | form, sent |

## 4. Plans

| | Doctor Free | Doctor Enhanced | Clinic Free | Clinic paid |
|---|---|---|---|---|
| Profile on the site | yes | yes, "Approved" badge, higher in results and AI suggestions | yes | yes, **"Recommended"** tag, higher in results |
| Receives appointment requests | yes | yes (if chosen) | yes | yes |
| Online booking with slots | no | yes (if chosen) | no | no |
| Calendar connection (Google, Outlook) | no | yes | no | no |
| Schedule and booking settings | no | yes | no | no |
| Overview (stats) | no | yes | no | no |

- Enhanced: $99 per year at launch, renews at $299 per year, cancel anytime. Paid by card.
- A clinic's paid plan gives only the "Recommended" tag and a higher place in the results. Design the tag for the results card and the clinic page.
- Pay-per-lead, Growth Partner: **Phase 2**.

## 5. How a patient reaches a doctor or clinic

### 5.1 Request (every doctor without online booking, every clinic)

- Form: first name, last name, email, phone, reason for the visit, visit type; **location** when the doctor or clinic has several addresses.
- A signed-in patient: the form is prefilled from the account. A guest confirms with a code sent to the email.
- The request arrives in the provider's or clinic's portal as **Pending**.
- The provider or clinic **accepts** (Confirmed) or **declines** (Cancelled). The patient gets an email either way.
- After a request the patient sees "Request sent, the provider will confirm".

### 5.2 Request to a clinic

- Same form plus **Preferred provider**: "Any" or one of the clinic's doctors.
- The choice is a wish only. The clinic sees it in the request and decides who sees the patient. The chosen doctor gets nothing.
- A clinic has no slots and no calendar; its staff read requests and contact patients themselves.

### 5.3 Online booking (Enhanced doctor who chose it)

- Patient picks a location (if several), then a day and a free time. Taken or past times are not shown. Time zone label next to the times.
- Confirmation screen, then the booking is **Confirmed** at once.
- The booking appears in the doctor's portal and in the connected Google or Outlook calendar; doctor and patient get a confirmation email.
- Enhanced doctor with no working hours set: the request form is shown instead of slots.

### 5.4 Unclaimed profile

- Request appointment works as 5.1, but the request goes to the Hospital.com admin. The form has a note that Hospital.com receives the request and passes it to the practice.
- "Show phone number" reveals the phone.

## 6. Linking doctors and clinics

A clinic page lists its doctors; a doctor profile lists the clinics where the doctor works. Each opens the other's profile. The link also feeds "Preferred provider" (5.2).

### 6.1 Doctor adds a clinic

1. Signed-in doctor opens a clinic page → **"I work here"** (or adds the clinic from the portal, section 8.3).
2. Claimed clinic: the clinic gets a request in its portal: "<Doctor> says they work at your clinic" → **Approve** / **Decline**. Until approved, the link is Pending and not shown publicly.
3. Unclaimed clinic: the link is made at once.
4. Approved: the doctor appears in the clinic's care team; the clinic can remove the doctor later.

### 6.2 Clinic adds a doctor

1. In the portal, the clinic searches the site for the doctor → **Add**.
2. Claimed doctor: the doctor gets a request in the portal → **Approve** / **Decline**. Unclaimed doctor: linked at once.
3. **Doctor not found:** the clinic creates the doctor's profile: the same fields as a doctor profile, plus a photo. This creates an **unclaimed** doctor profile, which the doctor can later claim.
4. Either side can remove the link.

### States

| Screen | States |
|---|---|
| "I work here" on a clinic page | shown to signed-in doctors only; sent; pending; linked |
| Link request in a portal | pending (approve, decline), approved, declined |
| Care team / My clinics list | linked, pending, removed |
| Create doctor profile (clinic) | empty form, filled, errors, created |

## 7. Doctor portal vs clinic portal

| | Doctor | Clinic |
|---|---|---|
| Account (details, password, delete) | yes | yes |
| Profile editing | yes | yes |
| Locations (several addresses) | yes | yes |
| Requests | yes | yes, with preferred provider |
| Online bookings | Enhanced | no |
| Schedule, booking mode, cancellation window | Enhanced | no |
| Calendar connection | Enhanced | no |
| Overview stats | Enhanced | no |
| Linked clinics / Care team | linked clinics | care team + create doctor profile |
| Subscription and invoices | yes | yes |

## 8. Doctor portal

### 8.1 Tabs by plan

- Free: Account, My clinics, Appointments.
- Enhanced: also Overview, Calendar, Schedule (booking settings).
- A tab the plan does not include is not shown; a direct link opens Account.
- Enhanced but not yet approved: Calendar locked with "opens after your profile is verified"; no bookings.

### 8.2 Account

- Personal details: first name, last name, date of birth, phone, email, photo.
- Password change.
- Subscription: status (Active, Pending, Cancellation scheduled, Failed), subscribe with a saved or new card, cancel at the end of the period, resume, invoice history, saved card.
- Delete profile: confirmed by a code sent to the email.
- **Profile edits** are reviewed by the admin field by field: until approved, the public profile shows the old value and the portal shows "under review" on that field. A new photo applies at once.

### 8.3 My clinics (locations)

- List of the doctor's places.
- Add: pick a clinic already on the site (linking, 6.1) or enter a new address: name, specialty, address, city, phone, opening hours, website, time zone, insurances.
- A new address waits for admin approval before it shows in search.
- Remove: unlinks the doctor.
- Incoming link requests from clinics (6.2): approve, decline.

### 8.4 Appointments

- Bookings and requests by day, with the count per day: patient, time, location, visit type, reason, status (Pending, Confirmed, Cancelled).
- Request: Accept / Decline. A request whose time has passed cannot be accepted.
- Booking or accepted request: Cancel (asks for confirmation) / Reschedule. The patient gets an email.

### 8.5 Schedule (Enhanced)

- Per location: working days, start and end of the day, slot length (15, 20, 30, 45, 60, 90 min), time zone. "Apply to all locations".
- Booking mode: **Online booking** or **Requests only**. Both off is not possible.
- Cancellation window: hours before the start after which the patient cannot cancel online (0 to 168, default 24).

### 8.6 Calendar (Enhanced)

- Connect or disconnect Google Calendar and Outlook; with both, choose which one receives bookings.
- States: not connected, connecting, connected, error.

### 8.7 Overview (Enhanced)

- Profile visits, calls, bookings: total, this month, last 6 months.

### 8.8 Billing states

- Renewal failed: banner "Subscription renewal failed" + "Update card". After 5 business days without payment the profile is on hold (last in results, greyed, no bookings).

## 9. Clinic portal

### 9.1 Tabs

Account, Clinic profile, Locations, Care team, Requests, Subscription.

### 9.2 Account

Contact person's details, password, delete account (code by email).

### 9.3 Clinic profile

Name, photo, description, phone, website, opening hours, services, insurances, visit reasons, languages. Edits reviewed by the admin field by field, as for doctors.

### 9.4 Locations

Several addresses of one clinic: add, edit, remove. The patient picks the location in the request form.

### 9.5 Care team

- Doctors linked to the clinic: photo, name, specialty, status (linked, pending).
- Add a doctor from the site, create a doctor profile, remove a doctor, approve or decline a doctor's "I work here" request (section 6).

### 9.6 Requests

- List, newest first: patient name, email, phone, reason, visit type, location, preferred provider, date sent, status.
- Accept (Confirmed) / Decline (Cancelled); the patient gets an email. The clinic agrees the exact time with the patient by phone or email.
- Empty state.

### 9.7 Subscription

Paid plan with the "Recommended" tag: subscribe, cancel, invoices. Same states as the doctor's subscription.

## 10. Reviews on doctor and clinic pages

Two kinds, shown together in one block:

1. **From other sites:** average rating, number of reviews, and an AI summary labelled "AI summary of patient feedback from other sites". Review texts from other sites are never shown.
2. **Hospital.com reviews:** a patient rates and writes a review **after a completed appointment**, from the patient account. Shown with the patient's first name and date.

- States: only other sites, only Hospital.com reviews, both, none (block hidden).
- A doctor replying to reviews: **Phase 2**.

## 11. Emails (content only, design later)

Provider or clinic: application approved or rejected; new request; new booking; booking cancelled or rescheduled by the patient; profile edits reviewed; link request from a clinic or doctor; renewal reminder; renewal failed; plan downgraded. Patient: request sent, accepted, declined; booking confirmed; reminder 24 hours before; cancelled or rescheduled by the provider.

## 12. Not in this design

- Admin panel (standard admin, no design).
- Facilitator portal, document and licence verification, pay-per-lead, Growth Partner, replies to reviews, notification bell: **Phase 2**.
- Global Care: 5 static landing pages with an inquiry form that goes to the admin (separate task).

## 13. Layout

- Desktop design at 1440 px; wider screens keep the content at a maximum width, centred, with full-width backgrounds. Tablet 768 to 1279 px, mobile 320 to 767 px.
- Portals: desktop first, readable on mobile.

## 14. Open questions (design with the default, leave a Figma comment)

- Can one clinic account manage branches in other cities as separate profiles, or only several addresses of one profile? Default: several addresses of one profile.
- Does the clinic see bookings a patient made with one of its doctors through the doctor's own profile? Default: no.
- Clinic paid plan price: not set yet. Design the plan block without a fixed price.
