# 4. Non-Functional Requirements

## 4.1 Performance

- Page load, layouts, browsers, accessibility and search results time: section 3.0.5.
- AI chat answer time: section 3.8.10.
- Any other action shows its result within 5 seconds.
- The site serves 10,000 people at the same time without slowing down.

## 4.2 Availability and recovery

- Availability: 99.5% per month, scheduled maintenance excluded.
- Scheduled maintenance runs between 02:00 and 06:00 Eastern Time. Providers are told by email 24 hours before.
- Data is backed up more often than once a day; copies are kept in a second region; a restore is tested before launch.
- A release goes out only after its checks pass.
- [Phase 2] The site keeps working when one data centre fails; releases without downtime.

## 4.3 Security

- All data is encrypted in transit and at rest.
- Sign-in, codes, sessions and attempt limits: section 3.9. A Google sign-in opens only the account with the same email. Confirmation and reset codes work once and only for their own account.
- Existing users set a new password at launch.
- Only Hospital.com pages can call the service. Links taken from collected data cannot run scripts on the site.
- The number of requests one visitor sends is limited.
- A Manager cannot raise their own rights or open user accounts. Every admin action is recorded (section 3.14.1).
- Every opening of a kept chat is recorded (CHAT-HIST-04).
- Logs keep no passwords, access keys or chat text about health; logs are not public; chat text is not sent to outside tools.
- Databases and internal services are closed to the internet; staff reach them with two-factor log-in.
- Every key and secret is held in Hospital.com's own cloud account and can be changed; the platform restarts without the vendor.
- Signing keys that were publicly downloadable are replaced; sessions opened with them are ended; their misuse is checked.
- Only genuine events from the payment provider change a plan; each payment event is counted once. Deleting a provider account ends the paid subscription.

## 4.4 Compliance

HIPAA (US) and PHIPA (Ontario). Audit records are kept for at least 6 years. Data stays in the user's country: Canada for Canadian users, the US for US users.

## 4.5 Confirmation of destructive actions

These actions ask for confirmation in a dialog that states the consequences:

- An admin changes a provider's plan: the dialog states what changes for the provider's billing, cabinet and profile.
- An admin deactivates a provider: the dialog states how many upcoming appointments the provider has.
- An admin rejects an application, a profile change or a removal request: the dialog asks for an optional reason.
- An admin deletes a user (ADM-USR-03).
- A patient deletes the account: confirmed with a code sent by email (ACC-PRV-04).
- A provider deletes the account: confirmed with a code sent by email (PCAB-ACC-03).
- [Phase 2] Deactivating a facilitator; changing a provider's lead price.

# 5. External Interface Requirements

Each outside service is named with what the product sends and receives and what happens when it does not answer.

## 5.1 Anthropic: Claude Sonnet

Writes the AI chat answers (section 3.8) and runs AI search (sections 3.2, 3.3). Receives the message text and the context of the chat; never receives payment data. A BAA with Anthropic covers this use; message content is not used to train models.

When it does not answer: the chat retries once, then shows "Our health assistant is temporarily unavailable. Please try again or browse our provider directory." AI search falls back to classic search.

## 5.2 Twilio

- Sends the text message with the claim code (PROV-CLM-02).
- Gives every paid provider a tracking number and forwards calls to the provider's own number; the call date, time, duration and status are recorded (section 3.11.2).
- [TBD] Booking confirmations and reminders by text message.

When it does not answer: calls are still forwarded.

## 5.3 Stripe

- Takes the card payment for Enhanced and renews it every year (sections 3.4.2, 3.12.8). Hospital.com keeps only the card brand, last 4 digits, cardholder name and expiry.
- [Phase 2] Monthly invoices for pay-per-lead.

When it does not answer: the provider sees "Payment processing temporarily unavailable."; no charge is made and the plan does not change.

## 5.4 Google Calendar and Microsoft Calendar

A doctor connects a calendar; confirmed appointments are added to it and cancelled ones removed (section 3.12.6). The event holds the date, time and patient name, never the reason for the visit.

[TBD] Does a video visit get a Google Meet link created in the doctor's Google calendar (BOOK-SLOT-05)?

When it does not answer: booking keeps working (BOOK-REL-03).

## 5.5 Google Maps

Draws the map in search results and on profiles. Receives coordinates only, no patient data.

When it does not answer: the map is hidden; results show as a list; a profile shows the address as text.

## 5.6 Email

Sends every message in section 3.15. Messages carry no reason for a visit and no other free text from the patient.

# 6. System Constraints

- **SC-01:** Data storage: AWS Canada for Canadian users, AWS USA for US users. Both regions support BAAs.
- **SC-02:** English only. Launch regions: Texas and Ontario. Quebec visitors see the coverage page (section 3.0.4).
- **SC-03:** The city is detected from the connection; the browser is not asked for the location.
- **SC-04:** Messages to users are emails; the only text message is the claim code. [TBD] Booking text messages.
- **SC-05:** Calendars: Google and Microsoft only.
- **SC-06:** [Phase 2] Facilitators. At launch Global Care inquiries go to the admin and by email to Hospital.com.
- **SC-07:** No new data collection in phase 1; the directory uses the data already collected (section 3.16). Texts from other sites are rewritten by AI, never copied.
- **SC-08:** Health data (chats, symptoms, what the assistant remembered) is kept apart from profile data, with consent, role-based access and recorded access (section 8.2).
- **SC-09:** AI model: Claude Sonnet for the AI chat and AI search.
- **SC-10:** No emoji in AI chat answers.
- **SC-11:** Per-state or per-province infrastructure is not required.
- **SC-12:** Hospital.com owns and has access to all data, accounts and secrets.
- **SC-13:** No outside analytics tools; counts are kept on the site (section 3.11).

# 7. User Stories and Acceptance Criteria

Each subsection of section 3 opens with its user story and ends with its acceptance criteria.

# 8. Data Requirements

## 8.1 Data Collected per User Type

### 8.1.1 Guest

Location detected from the connection, chosen location, guest session, chat of the current guest session (deleted when the session ends, CHAT-GST-05), message count, Terms and Privacy acceptance (CHAT-ENT-02), booking details (first name, last name, email, phone, reason for the visit), campaign parameters of the link the guest arrived from.

### 8.1.2 Patient

Email, password, first name, last name, location, photo, email switches, chat history with consent, what the AI assistant remembered, appointments, saved doctors and clinics, Terms and Privacy acceptance.

### 8.1.3 Provider: doctor

Account holder, profile fields, locations with address, phone and website, schedule per location, booking mode, cancellation window, plan, subscription status and renewal date, card details kept by Stripe, appointments and requests, profile change requests, tracking number and call records.

### 8.1.4 Provider: clinic

Account holder, clinic profile, care team, requests with the preferred doctor.

### 8.1.5 Collected profile

The fields in DATA-PRF-01, the source of each field and each merge decision (DATA-MRG-04). No account, no email, no photo.

### 8.1.6 Admin and Manager

Name, email, role, record of actions.

### 8.1.7 Facilitator

[Phase 2]

## 8.2 Health Data Isolation

Chats, symptom descriptions and what the AI assistant remembered are kept apart from profile data, encrypted, in the user's country. Only the patient sees them. Staff have no view of chat content; every opening of a kept chat is recorded (CHAT-HIST-04). Global Care inquiries carry no chat data.

## 8.3 Data Retention

- Provider data: for the subscription and the period the law requires.
- Lead, payment and invoice records: per tax and business-record requirements.
- Audit records: at least 6 years.
- Retention periods for patient data, chats and consent records follow the Privacy Policy.

## 8.4 Access Control Matrix

- **Guest:** directory, profiles, AI chat within the guest limits, booking and requests with email code, Global Care inquiry form.
- **Patient:** everything a guest has, plus chat history, appointments, saved, account settings.
- **Doctor on Free:** cabinet tabs Account, My clinics, Appointments (PCAB-TAB-01).
- **Doctor on Enhanced:** also Overview, Calendar, Portal (PCAB-TAB-02).
- **Clinic:** cabinet tabs Account, Clinic profile, Care team, Requests (CCAB-TAB-01).
- **Manager:** the admin panel without plans, subscriptions, invoices, lead costs, revenue and role changes (ADM-ROLE-02).
- **Admin:** the whole admin panel.
- **Facilitator:** [Phase 2]

## 8.5 Data Shared with Third Parties

- **Anthropic:** message text for the answer. Covered by a BAA; not used for training.
- **Twilio:** the profile phone for the claim code; provider phone numbers, tracking numbers and call records.
- **Stripe:** card and billing address of the provider.
- **Google and Microsoft calendars:** appointment date, time and patient name.
- **Google Maps:** coordinates only.
- **Email service:** recipient address and message text without visit reasons.
- **Facilitators:** [Phase 2] Global Care inquiry data only.

# 9. Legal and Compliance

## 9.1 Resolved Items

### 9.1.1 Data Storage Location

AWS Canada for Canadian users, AWS USA for US users. Per-jurisdiction servers are not required.

### 9.1.2 Corrections and Removal of Collected Profiles

A provider can ask to correct or remove a collected profile ("Request edit", DOC-ACT-02) or claim it (section 3.4.3).

### 9.1.3 Texts from Other Sites

Descriptions are rewritten by AI. Star ratings and review counts may be shown as they are. Reviews are shown only as an AI summary, never word for word (DOC-REV-02, DOC-REV-03).

### 9.1.4 Admin Access to Chats

Staff have no view of chat content (CHAT-HIST-04). [Phase 2] Admin access to chat summaries.

### 9.1.5 Guest Chat

A guest uses the AI chat after accepting the Terms, within a message limit; the guest is invited to sign up after the limit (section 3.8.2).

### 9.1.6 Medication References

The assistant may name medication categories and active ingredients for general education, with a disclaimer. It gives no advice to a specific person on taking, avoiding, switching or dosing a medicine (section 3.8.5).

