# SOFTWARE REQUIREMENTS SPECIFICATION

## Hospital.com

Version 3.1 (draft) · December 2026

| Change | Version | Date |
| --- | --- | --- |
| Updated Haiku to Sonnet, Emergency Bot flow Update, Multiple branches (locations) in Providers card | V 2.3 | 12 Apr 2026 |
| Booking Cancellation, Tiers | V 2.4 | 2 Jun 2026 |
| MVP scope, new design, clinics, cabinets, admin, notifications, directory data, analytics | V 3.0 draft | 11 Dec 2026 |
| Section 3 follows the MVP feature list; MVP, Phase 2 and TBD marked per feature and requirement; open issues in one list | V 3.1 draft | 14 Dec 2026 |

# 1. Introduction

## 1.1 Purpose

This SRS defines the functional and non-functional requirements for the Hospital.com MVP: a health platform that combines an AI chat, a directory of doctors and clinics, booking, and provider plans. It is the single requirements document for the client, design, development and QA.

## 1.2 Scope

A patient describes a health concern to the AI chat in plain words, finds a doctor or clinic in the directory, and books an appointment or sends an appointment request. Doctors and clinics claim their profiles and pay for a plan to get more patients.

- Launch regions: Texas and Ontario. Language: English only.
- Launch: mid to late January 2027.
- Monetisation: Free and Enhanced plans for providers, paid by card.

### 1.2.1 MVP

{{SCOPE_MVP}}

### 1.2.2 Phase 2

{{SCOPE_P2}}

### 1.2.3 TBD: scope not decided

{{SCOPE_TBD}}

## 1.3 Document conventions

- Section 3 has one subsection per feature of the MVP feature list, with the same number (feature 4.6 is section 3.4.6).
- Each requirement has a permanent ID (for example SR-LIST-11). The ID is used in design, development, QA and change requests.
- Phase labels: **MVP**: in the launch scope. **Phase 2**: after launch. **TBD**: whether and how it is built is not decided.
- A feature without its own requirements is described in one paragraph.
- Open questions are listed in section 9.

## 1.4 Definitions and Abbreviations

{{DEFINITIONS}}
- **Free:** the provider plan at $0 (section 3.11.2).
- **Enhanced:** the paid annual provider plan (section 3.11.2).
- **Lead:** a tracked patient action attributed to a provider profile: a website click, a call, a booking or a request (section 3.13.1).
- **Controlled Act:** an action regulated under the Ontario Regulated Health Professions Act (RHPA), s. 27(2), including diagnosis and prescribing. The AI chat performs no controlled act.
- **Information Custodian:** the legal role, under PHIPA, of the entity responsible for personal health information. Hospital.com is the information custodian for all user-generated health data on the platform.
- **HIPAA:** Health Insurance Portability and Accountability Act (US).
- **PHIPA:** Personal Health Information Protection Act (Ontario, Canada).
- **RHPA:** Regulated Health Professions Act (Ontario, Canada).
- **BAA:** Business Associate Agreement.
- **MVP:** Minimum Viable Product.

## 1.5 References

- MVP feature list (Google Sheet "Hospital.com MVP feature list").
- Approved design: Figma, page "UI Screens".
- Detailed requirement set with acceptance criteria, by the same requirement IDs.

# 2. Overall Description

## 2.1 Product Vision

Hospital.com connects patients in the US and Canada with doctors and clinics. The AI chat gives general health information, never a diagnosis, and suggests matching providers. The directory lists doctors and clinics from public registries and from their own sign-up. Providers receive bookings and requests and pay for a plan that gives them more visibility.

## 2.2 User Classes

| User | Description |
| --- | --- |
| Guest | Browses the directory and profiles, uses the AI chat within the guest limits (section 3.8.1), books or sends a request with email code confirmation (section 3.7.3). |
| Patient | A signed-in user with a personal account: chat history with consent, bookings and requests, saved doctors and clinics, account settings (section 3.10). |
| Provider: doctor | A doctor with a provider account, on Free or Enhanced (section 3.11.2). On Enhanced the doctor chooses online booking or requests only. Works in the doctor portal (section 3.11). |
| Provider: clinic | A clinic with its own account, separate from its doctors. Receives appointment requests, with the patient's preferred doctor where chosen. Works in the clinic portal (section 3.6.2). |
| Unclaimed profile | A doctor or clinic profile built from public data, with no account behind it. Shown in the directory; requests to it go to the admin as leads; its owner can claim it (section 3.9.3). |
| Facilitator | Phase 2. At launch, Global Care inquiries go to the admin. |
| Admin | A team member with full access to the admin panel (section 3.13). |
| Manager | A team member with the admin panel without payments, costs and role changes (section 3.14.4). |

## 2.3 Assumptions

- The site is in English only.
- Search, chat suggestions and profiles cover Texas and Ontario; Quebec visitors see a coverage page (section 3.2.5).
- The insurance filter applies to US locations only.
- The AI chat gives general health information only, never a diagnosis or a prescription.
- Messages to users are emails; the only text message is the claim code (section 3.7.6).

## 2.4 Dependencies

- Data already collected for Texas and Ontario, cleaned and matched to public registries (section 3.1).
- Access to the payment provider account for the Enhanced plan (section 3.11.2).
- Design for the provider and clinic portals, the after-submit screen of a request to an unclaimed profile and the email templates (features marked "needed" in the feature list).
