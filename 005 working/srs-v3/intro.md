**SOFTWARE REQUIREMENTS SPECIFICATION**

**Hospital.com**

Version 3.0 (draft)

December 2026

| Updated Haiku to Sonnet, Emergency Bot flow Update, Multiple branches (locations) in Providers card | V 2.3 | 12/Apr/26 |
| --- | --- | --- |
| Booking Cancellation, Tiers | V 2.4 | 2 June |
| MVP scope, new design, clinics, cabinets, admin, notifications, directory data, analytics | V 3.0 draft | 11 Dec 2026 |

# 1. Introduction

## 1.1 Purpose

This SRS defines the functional and non-functional requirements for the Hospital.com MVP: a health platform that combines an AI chat, a directory of doctors and clinics, booking, and provider plans.

## 1.2 Project Scope

A patient describes a health concern to the AI chat in plain words, finds a doctor or clinic in the directory, and books an appointment or sends an appointment request. Doctors and clinics claim their profiles and pay for a subscription to get more patients.

- Launch regions: Texas and Ontario.
- Language: English only.
- Launch: mid to late January 2027.
- Monetisation: Free and Enhanced plans for providers, paid by card.

In the MVP: the new design of every page; home; Find Care and search results; doctor and clinic profiles; booking and appointment requests; the AI chat with booking inside; sign-up, log-in and claim; patient account; provider and clinic cabinets; the admin panel; notifications; analytics; directory data; Global Care landing pages with a lead form.

Phase 2: facilitator portal; Global Care clinic profiles and AI chat; Care Journeys in the chat; notification bell; switching between a personal and a provider account; other regions and languages; search suggestions while typing; pay-per-lead billing; Growth Partner plan.

Not decided:

- What data is kept about patients, and for how long?
- Is Growth Partner in the MVP?
- Global Care business model: through facilitators, directly with clinics, or both?
- What does a search for a location outside Texas and Ontario show, and what location is prefilled for a visitor outside them?
- Do clinics have their own paid plan and price?

## 1.3 Definitions and Abbreviations

{{DEFINITIONS}}
- **Free:** the provider plan at $0 (section 3.4).
- **Enhanced:** the paid annual provider plan (section 3.4).
- **Lead:** a tracked patient action attributed to a provider profile: a website click, a call, a booking or a request (section 3.14).
- **Controlled Act:** an action regulated under the Ontario Regulated Health Professions Act (RHPA), s. 27(2), including diagnosis and prescribing. The AI chat performs no controlled act.
- **Information Custodian:** the legal role, under PHIPA, of the entity responsible for personal health information. Hospital.com is the information custodian for all user-generated health data on the platform.
- **HIPAA:** Health Insurance Portability and Accountability Act (US).
- **PHIPA:** Personal Health Information Protection Act (Ontario, Canada).
- **RHPA:** Regulated Health Professions Act (Ontario, Canada).
- **BAA:** Business Associate Agreement.
- **MVP:** Minimum Viable Product.

# 2. Overall System Description

## 2.1 Product Vision

Hospital.com connects patients in the US and Canada with doctors and clinics. The AI chat gives general health information, never a diagnosis, and suggests matching providers. The directory lists doctors and clinics from public registries and from their own sign-up. Providers receive bookings and requests and pay for a plan that gives them more visibility.

## 2.2 User Types and Roles

### 2.2.1 Guest

Browses the directory and profiles, uses the AI chat within the guest limits (section 3.8), books or sends a request with email code confirmation (section 3.7).

### 2.2.2 Patient

A signed-in user with a personal account: chat history with consent, bookings and requests, saved doctors and clinics, account settings (section 3.10).

### 2.2.3 Provider: doctor

A doctor with a provider account, on Free or Enhanced (section 3.4). On Enhanced the doctor chooses online booking or requests only. Works in the provider cabinet (section 3.12).

### 2.2.4 Provider: clinic

A clinic with its own account, separate from its doctors. Receives appointment requests, with the patient's preferred doctor where chosen. Works in the clinic cabinet (section 3.13).

### 2.2.5 Unclaimed profile

A doctor or clinic profile built from public data, with no account behind it. Shown in the directory; requests to it go to the admin as leads; its owner can claim it (section 3.4).

### 2.2.6 Facilitator

Phase 2. At launch, Global Care inquiries go to the admin.

### 2.2.7 Admin

A team member with full access to the admin panel (section 3.14).

### 2.2.8 Manager

A team member with the admin panel without payments, costs and role changes (section 3.14).

## 2.3 General Assumptions

- The site is in English only.
- Search, chat suggestions and profiles cover Texas and Ontario; Quebec visitors see a coverage page (section 3.0).
- The insurance filter applies to US locations only.
- The AI chat gives general health information only, never a diagnosis or a prescription.
- Messages to users are emails; the only text message is the claim code (section 3.15).
- The "Hospital.com Verified" badge does not imply credential verification.

## 2.4 Known Constraints

- Data storage: AWS Canada for Canadian users, AWS USA for US users. Both regions support BAAs. All data encrypted at rest (AES-256) and in transit (TLS 1.2+).
- Compliance with HIPAA (US) and PHIPA (Ontario) is a security and governance standard rather than a geographic one. Per-state or per-province dedicated servers are not a requirement.
- The client owns and has access to all data and accounts.

