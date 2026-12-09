# Clinics and doctors: questions for the client

Source: client and UX call 08.12 ([recording](https://fathom.video/calls/927070473), clinics from 1:09). Requirements: [PR #4](https://github.com/dataforest-ai/hospital_ba/pull/4).

## Decided on the call (in the requirements)

- Clinic and doctor are separate accounts with their own cabinets; sign-up offers patient, doctor or clinic.
- Sign-up offers an existing scraped profile to claim; claim by email or phone.
- A clinic on any plan receives requests; a paid clinic adds doctors to its page, no confirmation by the doctor at launch.
- A request with a preferred provider goes to the clinic; the clinic decides.
- A request to an unclaimed profile goes to the admin as a lead; every request is a lead in the admin.
- Paid doctor: online booking or requests only (BA, 09.12). Free doctor: requests only.

## To ask the client

1. An unclaimed clinic already has doctors linked from the collected data. Are they shown on its page? When it is claimed on Free: kept, hidden or removed? On paid: does the care team start from them? Paid to Free: what happens to the care team?
2. Can a doctor remove themselves from a clinic? Can the clinic remove a doctor linked from the data?
3. Is the clinic shown on the profile of a doctor it added? (BA: postponed, ask)
4. One clinic account for several locations, or one account per location?
5. Does a clinic edit its own profile, or only through an admin?
6. What else is in the clinic cabinet besides requests and the care team?
7. Clinic plan: its own price, or the doctor plans? What else does a paid clinic get?
8. Where do the clinic services for "visit type" come from, and who fills them in?
9. Where does the clinic photo come from?
10. After a request to an unclaimed profile, what does the patient see and get by email?
11. Does the setting that turns booking and requests off for a doctor stay?
12. Sign-up matching: besides phone and email, by name and location?
13. Sign-up design: clinic as a third option, or doctor / clinic after "Provider"? (Sigma)
14. When a patient books a care team doctor from the doctor's profile, does the clinic see it?

## For development (as built on stage, 08.12)

- Clinic is a place record without an account; doctors link to it themselves; a booking from a clinic page goes to the clinic's primary doctor, or the first one; no doctors means an error.
- Clinic has no plan and no photo field.
- Doctor booking mode exists: calendar, request only, disabled; online booking already requires the paid plan and approval.
