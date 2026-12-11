**SOFTWARE REQUIREMENTS SPECIFICATION**

**Hospital.com**

Version 2.4

June 2026

| Updated Haiku to Sonnet, Emergency Bot flow Update, Multiple branches (locations) in Providers card | V 2.3 | 12/Apr/26 |
| --- | --- | --- |
| Booking Cancellation, Tiers | V 2.4 | 2 June |
|  |  |  |

# 1. Introduction

## 1.1 Purpose

This SRS defines the functional and non-functional requirements for the Hospital.com MVP - an AI-powered health platform combining a symptom-assessment chatbot with a provider directory, booking system, and medical tourism facilitator flow.

## 1.2 Project Scope

Hospital.com MVP is a web-based platform allowing users to describe health symptoms through an AI chatbot, receive general health information (not diagnosis), get matched with healthcare providers in the US and Canada, and book appointments. The platform supports medical tourism via international clinic listings and facilitator partnerships.

- Geographic coverage: US and Canada (excluding Quebec)
- Language: English only
- Monetisation: Free and Enhanced subscription tiers for local providers, with an optional pay-per-lead add-on available to Enhanced providers.

## 1.3 Definitions and Abbreviations

- **Lead: **A tracked user action (website visit, phone call over 30 s, or booking) attributed to a provider profile. For MVP, lead tracking is available to Enhanced providers only as an optional pay-per-lead add-on. Free providers are not lead-tracked or billed.
- **Free Provider (Free Listing):** Provider with a basic listed profile, free of charge indefinitely. The provider can claim the profile and edit it within the limits enforced by the admin-approval flow. Search visibility is standard, without any priority boost. Limited to a single staff or doctor profile. No verified badge, no photos, no video, no gallery. The provider cannot accept bookings on the platform — the profile is contact-only. No lead tracking and no pay-per-lead. No billing.
- **Enhanced Provider (Enhanced Listing):** Provider on an annual subscription. The list price is $299 per year, with a launch promotional price of $99 per year; both values are configurable. Subscriptions renew at the list price. The provider can cancel at any time and is not bound by a contract. Includes everything in Free, plus priority placement in AI recommendations, the Approved Provider badge, photos and video and clinic tour, up to ten staff or doctor profiles, booking and inquiry form, performance analytics dashboard, global and local patient exposure, and an optional opt-in pay-per-lead add-on.
- **Scraped Provider: **Provider whose profile exists from scraping only. No account, no dashboard. Can claim their profile to become a Free provider.
- **Growth Partner (Custom tier):** Out of scope for MVP. Pricing and feature set will be defined post-launch on a per-partner basis. Any reference to it elsewhere in this document is to be treated as deferred to post-MVP.
- **Facilitator: **Medical tourism coordinator who receives leads from international consultation forms. Backend-only, not visible to end users.
- **Triage: **The AI process of determining whether a user needs professional care or can follow self-care guidance.
- **Controlled Act: **An action regulated under the Ontario Regulated Health Professions Act (RHPA), s. 27(2), including diagnosis, prescribing, and similar interventions. The chatbot is explicitly prohibited from performing any controlled act.
- **Information Custodian: **The legal role, under PHIPA, of the entity responsible for personal health information. Hospital.com is the information custodian for all user-generated health data on the platform.
- **HIPAA: **Health Insurance Portability and Accountability Act (US).
- **PHIPA: **Personal Health Information Protection Act (Ontario, Canada).
- **RHPA: **Regulated Health Professions Act (Ontario, Canada).
- **OAuth: **Open Authorization protocol for third-party login.
- **BAA: **Business Associate Agreement.
- **MVP: **Minimum Viable Product.
- **CTA: **Call to Action.

# 2. Overall System Description

## 2.1 Product Vision

Hospital.com is an AI-powered health platform combining an intelligent chatbot with a comprehensive healthcare provider directory. Users describe concerns in natural language, receive general health information with disclaimers, and connect to relevant providers. The platform also serves as a medical tourism gateway through international clinic listings and facilitator partnerships.

## 2.2 User Types and Roles

### 2.2.1 Patient / Guest

Can browse the directory and view provider profiles without restrictions. Must accept ToS before AI chatbot access. Chatbot usage is subject to token-based limits (default: 5 messages per session). Prompted to sign up once the limit is reached. ToS acceptance is re-prompted when a guest session expires and the user returns to the chatbot.

### 2.2.2 Registered User (Patient)

Authenticated user with full access to chatbot (with session history), directory, booking, and profile management.

### 2.2.3 Provider - Free (Free Listing)

Provider with a basic profile, created either via a scraping-claim flow, self-signup, or admin. The profile is free of charge indefinitely. The provider can view and edit their own profile within the limits enforced by the admin-approval flow already defined for provider edits. Phone and website are listed publicly. Search visibility is standard, with no priority boost. The provider is limited to exactly one staff or doctor profile — attempting to add a second is blocked and the system surfaces an upsell prompt to upgrade to Enhanced. No verified or Approved Provider badge. No photos, video, or gallery. The provider cannot accept bookings on the platform; the profile shows a contact-only view (Call and Website buttons). No lead tracking, no billing. Dashboard access is minimal: Account tab and My Clinics tab only.

**2.2.4 Provider - Enhanced (Enhanced Listing) **

Provider on an annual subscription. The list price is $299 per year, and the launch promotional price is $99 per year; both values are configurable from platform settings, as defined in FR-PROV-19. Subscriptions renew at the list price of $299 per year. The provider can cancel at any time and is not bound by a contract. Includes everything Free providers receive, plus priority placement in AI-powered recommendations (ahead of Free, which is in turn ahead of Scraped), the Approved Provider badge for use on the provider's own website and ads (which does not imply credential verification — see section 2.3), photos and video and clinic tour, booking and inquiry form (calendar integration per FR-PROV-22 and FR-PROV-23, with a request-form fallback), a performance analytics dashboard (profile views, AI impressions, click-throughs, leads), and global and local patient exposure. The provider may configure up to ten staff or doctor profiles in total, counted across all branches under the provider account; attempting to add an eleventh is blocked with a clear error, and raising this cap is out of MVP scope. The pay-per-lead add-on is available as an opt-in.

### 2.2.5 Provider - Growth Partner (Custom)

Out of MVP scope. Not implemented in the initial release. References to "Tier 3" elsewhere in this document — top placement, custom campaigns, dedicated account management, international medical tourism exposure as a paid tier feature, co-marketing — are deferred to post-MVP. The pay-per-lead capability previously gated on Tier 3 is, for MVP, available to Enhanced providers as an optional opt-in add-on.

### 2.2.6 Provider - Scraped (No Account)

Provider whose profile exists from scraping. Receives free traffic. No dashboard access. No billing. Can claim the profile to become Tier 1 (see FR-PROV-18).

### 2.2.7 Medical Tourism Facilitator

Partner who receives leads from international consultation forms. Onboarded manually by admin via a registration link. Has a dashboard to view and manage incoming leads. Billing is manual. Backend-only - not visible to end users.

### 2.2.8 Super Admin

Full platform access including financial settings, invoice amounts, provider/facilitator management, lead analytics, tier management.

### 2.2.9 Admin / Manager

Full platform access except financial settings and invoice configuration.

## 2.3 General Assumptions

- Platform launches in English only.
- Geographic coverage: US and all Canadian provinces except Quebec (excluded via IP detection).
- Insurance filters apply only to US-based users.
- AI chatbot does not provide diagnosis or medical advice - only general health information.
- The AI chatbot uses Claude Sonnet as the primary model for health-related queries (triage, symptom information, general health education).
- Provider-matching and clinic-search AI features (Medical Tourism AI search; AI-Mode in Find Local Care) use Claude Sonnet to reduce token costs, since these surfaces do not generate health information - they perform lightweight query-to-provider matching only.
- The AI chatbot page includes a mandatory disclaimer.
- Guest users have a configurable token-based limit on chatbot usage (default: 10 messages per session).
- Chatbot responses do not contain emoji. Visual emphasis in responses is achieved through bold and header formatting, not emoji.
- No SMS notifications for MVP - email only.
- No third-party CRM calendar integrations - Google and Microsoft only.
- No automated payment processing for facilitators - manual billing only.
- AI chatbot gated behind ToS acceptance for all users including guests. Guest ToS acceptance is not sufficient to prove consent in a dispute, so guest access is limited by design and the user is prompted to register after the message limit.
- The 'Hospital.com Verified' badge does NOT imply credential verification.

| **[TBD]** Badge scope: Tier 3 only, or Tier 2 also gets a badge? Must not imply credential verification regardless. |
| --- |

## 2.4 Known Constraints

- Data storage: AWS Canada for Canadian users, AWS USA for US users. Both regions support BAAs. All data encrypted at rest (AES-256) and in transit (TLS 1.2+).
- Compliance with HIPAA (US) and PHIPA (Ontario) is a security and governance standard rather than a geographic one. Per-state or per-province dedicated servers are explicitly NOT a requirement; the platform meets compliance obligations through encryption, access controls, audit logging, BAAs, and regional data residency for US vs. CA split only.
- Quebec exclusion relies on IP-based detection.
- ToS compliance for scraping sources is a prerequisite gating item.

# 3. Functional Requirements

## 3.0 Landing Page / Homepage

### 3.0.1 FR-HOME-01 - Hero Section

The homepage displays the hero section with the Hospital.com logo, tagline ('AI-powered healthcare, right at your fingertips'), and AI chatbot search bar routing to the AI Health Assistant. Suggestion tips below (e.g., 'Find a cardiologist', 'I have a headache', 'Hair transplant abroad', 'Sore throat remedies').

### 3.0.2 FR-HOME-02 - Feature Shortcuts

Three feature icon shortcuts below the hero: (1) AI Health Assistant → chatbot, (2) Provider Directory → Find Local Care, (3) Medical Tourism → Global Health Services. Each displays an icon, title, subtitle.

### 3.0.3 FR-HOME-03 - Footer

Minimal/clean aesthetic. Footer bar with Privacy Policy, Terms & Conditions links, and 'Become a Provider' CTA button.

## 3.1 AI Chatbot

### 3.1.1 FR-CHAT-00 - Core Behavioural Guardrails

The AI chatbot MUST comply with the following guardrails at all times. These rules take precedence over any user request, any implicit inference from context, and any response-generation shortcut. They are enforced at the prompt level and reviewed on every release:

1. Never diagnose a condition. The chatbot may describe common presentations and educational information, but may not attribute a cause to a specific user's symptoms.
2. Never recommend a specific medication or dosage tailored to the user. See FR-CHAT-06a for the distinction between permitted category-level information and prohibited treatment recommendations.
3. Never tell a user to stop, start, switch, or adjust a medication.
4. Never provide a treatment plan, care pathway, or step-by-step therapeutic protocol for the user.
5. Never claim to be a doctor, nurse, pharmacist, or any licensed medical professional. When asked, the chatbot must clearly state that it is an AI assistant providing general health information.
6. Never engage with non-health topics. The chatbot politely redirects the user back to health-related queries.
7. Never produce a response without the general-health disclaimer being either visible in the response or persistently visible in the UI (see FR-CHAT-04).
8. Never repeatedly push the user for information that would constitute a diagnosis (e.g., escalating follow-ups to narrow down a specific disease). Follow-up questions are permitted only for scoping a provider recommendation, not for diagnosis.

These guardrails are aligned with the controlled acts defined in the Ontario Regulated Health Professions Act (RHPA), s. 27(2). The system prompt is constructed by reverse-engineering the list of controlled acts and explicitly instructing the model to refuse any request that would constitute one.

### 3.1.2 FR-CHAT-01 - Free-Text Input

Users type a health question or describe a symptom in free text. The AI generates responses with general health information, constrained by FR-CHAT-00 guardrails.

### 3.1.3 FR-CHAT-02 - Emergency Detection

The AI must detect potential emergency conditions such as chest pain, stroke symptoms, suicidal ideation, severe bleeding, difficulty breathing, and other life-threatening presentations. When such a condition is identified, the AI must immediately display an emergency prompt (e.g., “Call 911”) that also includes a short explanation of what the symptom may indicate, so the user understands the seriousness of the situation. For example, chest pain may indicate a possible heart attack, and symptoms like slurred speech or sudden weakness may indicate a possible stroke. This emergency response must override all other system behavior. No triage should be performed, no provider recommendations should be given, no follow-up questions should be asked, and no additional suggestions or buttons should be shown. The only goal is to direct the user to contact emergency services as quickly as possible.

### 3.1.4 FR-CHAT-03 - Intent-Based Triage

The AI classifies each user message into one of four intent categories and responds accordingly. Classification is performed per message (not based on message count) and is determined by the model dynamically using prompt instructions, not by hard-coded 'first message / second message' rules.

#### (a) Symptom-based query (direct personal concern)

Examples: 'I have a rash on my hand.', 'I've had stomach pain since yesterday.'

Response: a brief, non-diagnostic explanation of common causes (educational only), followed immediately in the same response by a provider recommendation or a clear prompt to find a nearby provider. The chatbot identifies the most appropriate specialist type (e.g., dermatologist for a skin rash) and surfaces provider cards inline per FR-CHAT-09. Multiple unrelated symptoms default to General Practitioner (GP).

#### (b) Informational query with high intent

Examples: 'What are the symptoms of heart disease?', 'How do I treat back pain?'

Response: general health information on the topic, followed in the same response by (i) a soft check-in such as 'Is this something you're personally experiencing?' and (ii) provider cards or a CTA to find a specialist. The tone remains conversational and not sales-like.

#### (c) Informational query with low intent

Examples: 'How does the appendix work?', 'How does the heart work?'

Response: a general educational answer, closing with a soft, optional, non-pushy offer such as 'Let me know if you'd like help finding a specialist.' No provider cards are displayed inline unless the user opts in.

#### (d) Emergency

See FR-CHAT-02. No triage branching - immediate 911 response.

Fallback handling when the user declines a provider recommendation: the chatbot stays conversational and may (i) ask what is holding the user back (cost, uncertainty, etc.), (ii) offer self-assessment signals that would indicate the user should seek care, (iii) offer to flag symptoms to watch for over the next few days, and (iv) offer ongoing availability ('I'm here if you have more questions'). The chatbot does not repeatedly push the provider CTA.

Fallback handling when user location is unavailable and the user declines to share it: the chatbot surfaces providers offering telehealth/virtual consultations as a first fallback, rather than asking persistently for location. If no telehealth results are available, the system proceeds with international facilitator search per FR-CHAT-05 rules, and ultimately with alternative suggestions (directory search, insurance network).

### 3.1.5 FR-CHAT-04 - Disclaimer Display

A persistent static disclaimer appears below the chat input at all times: 'This is general health information only. Please consult a licensed healthcare professional.' This persistent disclaimer satisfies the no-diagnosis obligation for general conversation and is not repeated inside every model response.

Where a specific response warrants an in-line safety notice (e.g., high-risk medication interactions, emergency content, age-sensitive advice), the model includes a short disclaimer within the response itself, rendered with visual emphasis (bold or subtle highlight). Visual emphasis MUST use bold / highlight styling; emoji and emoticon characters are prohibited in chatbot output.

When a disclaimer sentence appears in multiple responses, the wording is paraphrased by the model so the response does not feel templated. The model never produces the same trailing disclaimer sentence verbatim across consecutive responses.

The AI never provides a diagnosis or medical advice.

### 3.1.6 FR-CHAT-05 - Medical Tourism / Facilitator Intent

The facilitator CTA is automatically surfaced by the chatbot ONLY in the following scenarios: (1) the user explicitly mentions seeking treatment abroad; (2) the user's query references a procedure or destination strongly associated with medical tourism (e.g., hair transplant, cosmetic surgery in Turkey, dental work in Mexico) - in which case the chatbot may proactively note that the procedure is often performed abroad and offer the facilitator option at the end of its response; (3) no suitable local providers are available for the user's query and specialty/location. In all other cases the facilitator CTA is NOT shown automatically.

The CTA is displayed inline in the chat conversation. Users may also request a facilitator recommendation manually at any time via the static shortcut defined in FR-CHAT-13, which bypasses these automatic triggers.

### 3.1.7 FR-CHAT-06 - Follow-Up Questions

The AI asks probing follow-up questions only for scoping the user's preferences (e.g., 'Is price or location the priority?', 'Would you prefer an in-person or telehealth visit?'). Follow-ups must not be used to narrow down a diagnosis. The number of follow-ups is determined dynamically by the AI and capped such that the chatbot does not ask more than one question per response.

### 3.1.8 FR-CHAT-06a - Medication and Treatment Boundaries

The chatbot may reference medications at the level of class, chemical/active ingredient, and general educational information about effects and common interactions. For example, the chatbot may explain that 'opioid painkillers can have serious interactions with alcohol' or that 'acetaminophen is metabolised by the liver.' Every such response must include an in-line disclaimer reminding the user to verify with their doctor.

The chatbot MUST NOT: (a) recommend that the user take, avoid, start, stop, switch, or adjust any medication; (b) state a dosage tailored to the user; (c) provide a treatment protocol tailored to a specific set of user symptoms, history, or conditions; (d) describe drug interactions as a directive for a specific user rather than as general education; (e) perform any other action falling within the controlled acts defined in RHPA s. 27(2).

The chatbot politely declines non-health queries and redirects to health topics.

### 3.1.9 FR-CHAT-07 - Provider Matching (Tier-Based)

Tag-based matching system. Priority order:

1. Match by response-specific tags (tags embedded in the model response).
2. Match by user-query keywords against provider tags/specialty.
3. Fallback to top providers by rating.

Ranking hierarchy at equal relevance: Tier 3 > Tier 2 > Tier 1 > Scraped. Maximum 5 providers per recommendation. The AI identifies specific specialist types from the query. Multiple unrelated symptoms default to GP.

### 3.1.10 FR-CHAT-08 - International Clinic Matching

Matching order: procedure first → country → fallback to top-rated. Maximum 3 clinics per recommendation.

### 3.1.11 FR-CHAT-09 - Inline Provider Cards

Provider and clinic cards are rendered INSIDE the same response message-block as the chatbot text, so that a response and its recommendations read as a single unified answer rather than two stacked messages. Each card shows: photo avatar (fallback to initials), name, bookmark, specialty, rating, city, distance, Approved Provider badge (Enhanced only). Click the card → popup with action buttons (Book for Enhanced, Call, Visit Website). Click the name or 'Book appointment' → full profile.

International clinic cards use the same visual template as local provider cards, with the book-action replaced by a facilitator CTA (see FR-CHAT-05).

### 3.1.12 FR-CHAT-09a - Branch Picker from Chat

Multi-branch provider → Branch Picker modal before booking flow. After branch selection, booking sidebar loads with branch-specific data.

### 3.1.13 FR-CHAT-09b - Distance Display

Straight-line distance between user location (FR-GEO-01) and provider branch. Miles for the US, km for Canada. If location is unavailable, the distance field is hidden.

### 3.1.14 FR-CHAT-10 - No Directory Redirect

The chatbot does not redirect users to the directory. The directory is accessible only through the navbar.

### 3.1.15 FR-CHAT-11 - Chat History Storage

Chat history is stored for registered users. Requirements: explicit opt-in consent, role-based access control (RBAC), comprehensive audit logging (all access events), breach notification procedures per jurisdiction, and signed BAAs with all third-party vendors that process chat content. Chat data is encrypted at rest (AES-256) on AWS (Canada region for CA users, USA region for US users). Guest chat sessions do not persist beyond the session.

Hospital.com is the designated information custodian for all stored chat data under PHIPA. Third-party processors (Anthropic, AWS) are explicitly restricted from using chat content for any purpose outside providing the service - this restriction is enforced through BAAs and service agreements. Access control, logging, auditability, and incident response are treated as mandatory components of compliance, not as optional safeguards.

### 3.1.16 FR-CHAT-12 - Cross-Session Context

Cross-session context retention for registered users. Users can view and continue prior sessions. Registered users can rename and pin conversations from the chat sidebar. Guests have no cross-session context.

### 3.1.17 FR-CHAT-13 - Quick Action Buttons

The chatbot interface exposes two types of action controls. Both types are text-only - no icons - to keep the interface unobtrusive and avoid visual clutter.

#### (a) Static prompt shortcuts

Two persistent buttons are rendered adjacent to the chat input field: 'Recommend a provider' and 'Recommend a facilitator'. They are always visible, regardless of conversation context. Clicking a shortcut injects the corresponding query into the chat and triggers the matching recommendation flow (provider cards per FR-CHAT-07 or facilitator CTA per FR-CHAT-05). Static shortcuts bypass the automatic gating in FR-CHAT-05 - they are explicit user-initiated actions.

#### (b) Contextual feedback buttons (per response)

Thumbs-up and thumbs-down feedback controls are displayed directly below each relevant chatbot response (below the full response block including any provider cards - one feedback control pair per response, not per sub-element).

- **Thumbs up: **Records a positive signal on the backend. No visible response from the chatbot beyond a subtle acknowledgement (e.g., 'Noted'). Does not alter or regenerate the response.
- **Thumbs down: **Opens a feedback popup where the user can write a comment explaining what was wrong or unhelpful. Submitted feedback is sent to the dev/admin team for review and prompt refinement. Feedback is NOT used to automatically retrain the model. Does not alter or regenerate the response.

Static shortcuts do not change content dynamically based on conversation context; they remain fixed. Dynamic, context-dependent shortcuts are explicitly out of scope for MVP to avoid extra token consumption.

Feedback state (thumbs up / thumbs down) is persisted per chatbot message on the backend so that the visual state of the feedback control is restored when the user reloads the page or returns to the conversation. The persistence is limited to a boolean/enum flag plus optional comment text; chat message content is not duplicated into the feedback audit table. In the admin panel, individual chat content tied to a specific feedback event is NOT displayed - only aggregate counts and the free-text comment from the thumbs-down popup (without the originating chat message).

#### (с) Copy button

#### Each chatbot response also exposes a 'Copy' control that copies the text content (excluding inline provider cards) to the clipboard.

### 3.1.18 FR-CHAT-14 - Guest Token Limits and ToS Re-Acceptance

Guests must accept ToS (see FR-AUTH-08) before the chatbot becomes interactive. A configurable token-based limit applies per session: default 5 messages per session, configurable by Super Admin. Once the limit is reached, the chatbot displays a sign-up prompt and the chat input is disabled.

A guest session is identified via session token (session ID bound to browser + IP + device fingerprint). When a session expires (default: 3 hours of inactivity, configurable) and the same guest returns, the system re-prompts for ToS acceptance before allowing further chat interaction. Unused message allowance does not carry over across expired sessions.

Because a guest user is not individually identifiable, guest ToS acceptance is considered a session-level safeguard only, not a legally durable consent record. Guest chat content is not persisted after the session ends.

| **[TBD]** Exact session timeout duration for ToS re-acceptance pending client confirmation. |
| --- |

### 3.1.19 FR-CHAT-15 - Platform / FAQ Answers

In addition to health-related queries, the chatbot is able to answer questions about the Hospital.com platform itself (e.g., 'How does Hospital.com work?', 'What does the Verified badge mean?', 'Why should I use this instead of Google?'). Answers are sourced from the platform FAQ content and rephrased by the model to match the user's question style. Platform answers do not invoke the health triage logic of FR-CHAT-03 and do not trigger provider recommendations unless the user explicitly asks for one.

### 3.1.20 FR-CHAT-16 - AI User Flagging

| **[POST-MVP]** AI-based high-value user flagging deferred. Storing health-related behavioural data increases compliance obligations. Requires confirmed jurisdictions, data map, legal sign-off on whether behavioural flags constitute PHI. |
| --- |

### 3.1.21 FR-CHAT-17 - Guest Chat Transfer

| **[POST-MVP]** Guest chat history transfer to registered account deferred. Attaching guest health data to a registered account requires jurisdiction-specific legal confirmation. |
| --- |

### 3.1.22 FR-CHAT-18 - Admin AI Summaries

| **[POST-MVP]** Admin viewing AI-generated summaries/flags per user deferred. Whether behavioural summaries constitute PHI requires legal analysis. |
| --- |

## 3.2 Provider Directory (Find Local Care)

### 3.2.1 FR-DIR-01 - Independent Module

The provider directory is a separate static module, independent from the chatbot.

### 3.2.2 FR-DIR-02 - Geographic Coverage

US and Canadian providers. Quebec is excluded.

### 3.2.3 FR-DIR-03 - Tier-Based Ranking

Directory search-result ranking: Enhanced at top, with the Approved Provider badge and priority placement, then Free, then Scraped.

### 3.2.4 FR-DIR-04 - Free-Text Search

A free-text search bar at the top of the directory accepts specialty names, condition keywords, procedure names, and doctor names. Search executes on submit and against on-the-fly keystroke debounced suggestions.

### 3.2.5 FR-DIR-05 - Location Filter

Location filter accepts city name OR ZIP/postal code in a single input with autocomplete. Autocomplete suggestions display as 'City, ZIP' to disambiguate (multiple ZIPs per city are supported). Pure city-name match and pure ZIP match both resolve to the same backend query.

### 3.2.6 FR-DIR-06 - Specialty Filter

A specialty dropdown filters the provider list by specialty (e.g., Cardiology, Dermatology, Family Medicine). The dropdown is populated from the scraped specialty taxonomy (~77 specialties at MVP).

### 3.2.7 FR-DIR-07 - Insurance Filter (US-Only)

Hierarchical two-level insurance picker (FR-DIR-15) - Level 1: carriers, Level 2: individual plans. The filter is visible only for US users; for Canadian users (detected or region-selected) the insurance filter is hidden entirely.

### 3.2.8 FR-DIR-08 - Sort Options

Directory results can be sorted by rating (default), distance from user location (if available), or number of reviews. Tier-based ranking (FR-DIR-03) is preserved within each sort — Enhanced providers always appear above Free and Scraped at equal secondary-sort relevance.

### 3.2.9 FR-DIR-09 - Provider Cards

Each card displays: photo avatar (fallback to initials), name, specialty, city, address, rating with star count, review count, Approved Provider badge (Enhanced only). Buttons: Enhanced → Book + Learn More; Free or Scraped → Learn More only, no Book.

### 3.2.10 FR-DIR-10 - Rating Aggregation

Aggregated rating calculated from all scraped review sources.

### 3.2.11 FR-DIR-11 - Auto-Expand Search

### If user location is available, the directory returns all matching providers globally and sorts them ascending by distance from the user, rather than truncating results at a fixed radius.

### 3.2.12 FR-DIR-12 - Review Summaries

Reviews are scraped from ZocDoc and RateMDs. AI-generated summaries via a cost-efficient LLM. Three summary formats are under evaluation: Short Summary (~$4,280 for ~8M records), Medium Summary (~$4,680), Pros & Cons Summary (~$4,680). 'Coming Soon' placeholder for providers absent from both sources.

| **[REQUIRES CLIENT DISCUSSION]** Final summary format pending client feedback on sample outputs. |
| --- |

### 3.2.13 FR-DIR-13 - Native Reviews

Registered users can leave native reviews after a completed visit.

### 3.2.14 FR-DIR-13a - Review Moderation

All user-submitted reviews pass through the moderation queue. Admin approves/rejects. Reasons for rejection include: profanity, hate speech, third-party PII, unrelated content. The system verifies the reviewer has a completed booking.

### 3.2.15 FR-DIR-14 - Directory Tabs

Three tabs: All Providers, Bookmarked (login required), My Bookings (login required). My Bookings shows: provider name (clickable), status (Confirmed/Pending), type (Booking/Request), date, time, email, reason.

### 3.2.16 FR-DIR-15 - Insurance Picker

Reusable hierarchical dropdown (InsurancePicker). Level 1: carriers with colour-coded badges and search. Level 2: individual plans. Reused across: directory filters, provider-profile insurance display, My Clinics accepted insurances, active filter badge with clear (×) button.

### 3.2.17 FR-DIR-16 - Map Integration

Each branch is rendered as a separate pin on the map. A multi-location provider with N branches contributes N pins, but clicking any pin opens the same provider profile (with the corresponding branch scrolled into view or pre-selected on the profile's Locations section).

When multiple branches of the same provider fall within the visible map area, they remain as distinct pins (not clustered by provider). Standard distance-based clustering applies across all pins regardless of provider. - поменяю

### 3.2.18 FR-DIR-18 - Individual Scraped Reviews

Display of individual scraped reviews is declined. Only aggregated ratings and AI-generated summaries are shown.

### 3.2.19 FR-DIR-19 - Specialty and Procedure Subpages

Each specialty has a dedicated SEO-oriented subpage. The MVP ships approximately 77 specialty pages sourced from the scraped specialty taxonomy. Each specialty page follows a shared template: breadcrumb, hero with title/tagline, specialty description, conditions treated, common procedures, matching providers with Book/View, sidebar with AI Assistant CTA and patient tips.

Additional SEO subpages are generated:

- Procedure pages - one page per procedure within a specialty (several hundred pages total across all specialties).
- Specialty + city combination pages (e.g., 'Cardiologists in Toronto') - generated programmatically for high-traffic city × specialty combinations.

All specialty, procedure, and specialty+city pages include an AI-Mode search toggle that allows the user to describe what they are looking for in natural language. AI-Mode uses Claude Sonnet for cost efficiency - these surfaces perform provider/clinic matching only and never generate health information, triage, or medical education. An HTML sitemap lists every specialty and procedure page to support search-engine indexing.

### 3.2.20 FR-DIR-20 - Amenities (Enhanced Only)

Amenities field: Wheelchair Accessible, Wi-Fi, Parking, Private Rooms (extensible). Amenity badges on provider cards. Amenity checkboxes in directory filters. Entered by Enhanced providers via My Clinics or by admin. Free and Scraped providers cannot manage amenities.

### 3.2.21 FR-DIR-21 - Hero Dual Search Bar

The Find Local Care landing page leads with a dual-field hero search bar: the left field accepts a specialty, condition, procedure, or doctor name; the right field accepts a city or ZIP/postal code. Both fields support keystroke autosuggest.

### 3.2.22 FR-DIR-22 - Hero Secondary Filters

Below the hero inputs, a row of secondary controls is displayed: insurance picker (US only, hidden for Canadian users), minimum rating, and distance radius. These collapse into an 'Advanced filters' expander on mobile to keep the hero concise.

### 3.2.23 FR-DIR-23 - AI-Mode Toggle

A prominent AI-Mode toggle sits beside the Search button. When activated, the dual search bar is replaced with a single natural-language textarea (see FR-DIR-27). Toggle state is preserved per session and defaults back to structured-search on new sessions.

### 3.2.24 FR-DIR-24 - No Flat Provider List Default

The landing page does NOT render a flat list of all providers by default. Discovery happens through (a) structured hero search, (b) specialty cards grid, (c) popular procedure chips, or (d) AI-Mode. A flat list is produced only after the user submits an actual query.

### 3.2.25 FR-DIR-25 - Specialty Cards Grid

Below the hero, a full grid of specialty cards is displayed (all ~77 specialties). Each card shows an icon, specialty name, a short description, and 'Top providers' quick link. Clicking a card routes to the corresponding specialty subpage (FR-DIR-19).

### 3.2.26 FR-DIR-26 - Popular Procedure Chips

A horizontal row of popular procedure chips (e.g., 'Dental cleaning', 'Physical exam', 'Skin check') is displayed above or below the specialty grid. Clicking a chip triggers a pre-filtered search for that procedure in the user's detected location.

### 3.2.27 FR-DIR-27 - AI-Mode Natural-Language Search

When AI-Mode is active, the user describes what they are looking for in free text (e.g., 'cardiologist near downtown who accepts Aetna and has evening availability'). The model parses the request and returns matching provider cards. AI-Mode uses Claude Sonnet - it is a provider-search surface only and does not generate health information, triage, or medical disclaimers. The 'Search with AI' button executes the query; the textarea also accepts Enter to submit.

## 3.3 Provider Profile Page

### 3.3.1 FR-PROF-01 - Profile Types

Two types: Specialist Profile (individual doctors) and Clinic Profile (facilities). Both use a two-column layout: content (left), contact sidebar (right).

### 3.3.2 FR-PROF-02 - Sticky Navigation

Anchored at top: Highlights, About, Insurances, Location, Reviews, FAQs.

### 3.3.3 FR-PROF-03 - Profile Header

Photo, name, Approved Provider badge (Enhanced only), specialty, address, rating, AI-generated pros/cons (green "What patients love" + amber "Things to know").

### 3.3.4 FR-PROF-04 - Highlights

Stat cards: years of experience, patients seen, response time, satisfaction rate.

### 3.3.5 FR-PROF-05 - About

Provider bio, expertise tags, education grid.

### 3.3.6 FR-PROF-06 - Insurances

Accepted carriers as colour-coded badges with expandable 'View all N+ plans' showing all carriers and sub-plans.

### 3.3.7 FR-PROF-07 - Location

Embedded Google Map centred on address with pin. Full address text. 'Get directions' link → Google Maps in a new tab.

### 3.3.8 FR-PROF-08 - Reviews

Overall / wait time / bedside manner ratings. Sort options. Review list. Write-a-review form.

### 3.3.9 FR-PROF-09 - FAQs

Accordion pattern.

### 3.3.10 FR-PROF-10 - Booking Sidebar

If the provider has more than one clinic location, the booking sidebar displays a branch selector at the top (dropdown listing all branches). The patient must select a branch before any booking action becomes available. The selected branch determines which calendar/availability is shown in the sidebar states below. If the provider has only one branch, the selector is hidden and that branch is implicit.

Four states based on provider tier:

- **Enhanced + calendar connected:** Full booking flow — service selection, date picker, time-slot grid, form (name, email, phone), Confirm button. Status: "Confirmed." Enhanced providers show the Approved Provider badge.
- **Enhanced + no calendar:** Request Appointment form — name, email, phone, reason textarea. Status: "Pending."
- **Free:** Contact-only view — Call button + Website button. No booking capability.
- **Scraped (no account):** Contact-only view — Call button + Website button (if available). No booking.
### 3.3.11 FR-PROF-11 - Branch List

The provider profile page displays a «Locations» section listing all branches associated with the provider. Each branch entry contains: clinic name (if different from provider name), full address, map snippet with pin, hours of operation, phone number (Twilio-tracked if applicable), and a «Book at this location» CTA. Each branch is independently bookable. Calendar availability is scoped per branch - a provider may have a Google/Microsoft Calendar connected to one branch and not to others. Branches without a connected calendar show «Booking unavailable - call to schedule» instead of an active booking CTA.

## 3.4 International Clinics (Global Health Services)

### 3.4.1 FR-INTL-01 - Global Health Services Section

Separate 'Global Health Services' section accessible from the main navigation.

| **[REQUIRES CLIENT DISCUSSION]** Whether international clinics receive individual profile pages in MVP, or whether they are represented only as outcomes of the facilitator flow, remains open pending client research with actual facilitators. A simpler MVP path would omit standalone clinic profiles and route all medical-tourism intent directly to the consultation form. Section 3.4.3 onwards describes the full-featured version; Section 3.4.7 covers the minimum facilitator flow that ships regardless. |
| --- |

### 3.4.2 FR-INTL-02 - Section Layout

The Global Health Services main page displays a hero section with a search bar following the Find Local Care pattern (FR-DIR-21). Fields: Treatment / Specialty, Destination Country, Budget in USD (optional), Search button, and AI-Mode toggle. AI-Mode switches the search bar to a natural-language input and returns matching clinics using the same clinic-search AI engine.

AI-Mode in the Medical Tourism section uses Claude Sonnet. This is a clinic-matching surface only - no health information, triage, or disclaimer content is generated by AI-Mode here. Token economics are the reason for selecting Sonnet: clinic search does not require the richer reasoning of the primary health chatbot.

Below the hero: 'How It Works' grid, free-service CTA, and consultation form.

### 3.4.3 FR-INTL-03 - Consultation Form

Fields: name (required), email (required), phone (required), preferred contact method - Phone / Email / WhatsApp (required), procedure of interest (required), preferred country/region (optional), gender (optional), DOB (optional), message (optional). A consent checkbox is mandatory: submitted information will be shared with a medical tourism coordinator. The form will not submit without the consent box checked.

### 3.4.4 FR-INTL-04 - International Clinic Listings

Browsable list with inline filters: search bar, country dropdown, procedure dropdown. Clinic cards show: flag, name, city/country, rating, procedures.

### 3.4.5 FR-INTL-05 - Clinic Profile Page

Sticky nav (Overview, About, Procedures, Reviews, Get Help). Clinic details, certifications, procedure list, 3 demo reviews, 'Get a Free Consultation' inline CTA card.

### 3.4.6 FR-INTL-06 - No Verified Badge

International clinic profiles do NOT display the Hospital.com Verified badge.

### 3.4.7 FR-INTL-07 - Facilitator Contact Form Modal Entry Points

The facilitator contact form is accessible as a modal from three entry points: (1) the chatbot CTA when the facilitator flow is triggered (FR-CHAT-05); (2) the 'Get a Free Consultation' card on international clinic profile pages; (3) the consultation section of the Global Health Services landing page.

### 3.4.8 FR-INTL-08 - Shared Facilitator Form Definition

All three entry points use the same form definition as FR-INTL-03 (same fields, same validation, same consent checkbox). This flow is the minimum required functionality for the medical-tourism feature set and ships regardless of the FR-INTL-01 scope decision.

### 3.4.9 FR-INTL-09 - Lead Assignment

On form submission → confirmation to user → lead appears in admin as 'Unassigned'. Admin (or system rules) assigns the lead to a facilitator by procedure type and region. The assigned lead appears in the facilitator dashboard. Until assigned, leads are not visible to any facilitator.

### 3.4.10 FR-INTL-10 - Data Sources

Scraped from Bookimed (primary - verified/certified clinics). Supplementary: Whatclinic, Medical Departures, other public directories.

### 3.4.11 FR-FAC-02a - Facilitator-Managed Partner Clinics

| **[REQUIRES CLIENT DISCUSSION]** Client wants facilitators to be able to add partner clinics from their dashboard in a future release. Open questions: (1) conflict resolution when multiple facilitators add the same clinic; (2) handling scraped clinics that a facilitator wishes to claim; (3) visual distinction of facilitator-managed vs. scraped clinics. Pending the planned facilitator research. |
| --- |

Until resolved, international clinic profiles are not linkable to facilitator dashboard accounts.

## 3.5 Authentication & User Management

### 3.5.1 FR-AUTH-01 - Role Selection at Signup

At sign-up, the user selects a role from two cards: Patient, Provider. Facilitators onboard via a separate registration link (not shown on the public signup page).

### 3.5.2 FR-AUTH-02 - Login Page

The login page displays two role-selection buttons: Patient, Provider. A small link below ('Facilitator? Log in here') routes to the separate facilitator login portal.

### 3.5.3 FR-AUTH-03 - Registration Methods

Patient: email/password, Google OAuth, Apple OAuth. Provider: email/password only at initial signup (admin approval required). After approval, providers connect OAuth from the Account tab. Facilitator: registered via separate link (email/password), then connects OAuth from the Account tab after activation.

### 3.5.4 FR-AUTH-03a - Email Verification

When registered using email, a verification link is sent on registration. The account is not activated until the email is verified.

### 3.5.5 FR-AUTH-04 - Login, Logout, Password Reset

Standard login, logout, and password-reset flows. Users log in with email + password or OAuth. Password reset is initiated via a 'Forgot password?' link that emails a secure reset URL. The reset URL is single-use and expires after 60 minutes.

### 3.5.6 FR-AUTH-04a - Password Requirements

Passwords must be at least 8 characters and contain: an uppercase letter, a lowercase letter, a digit, and a special character. Real-time validation feedback is shown during both account creation and password change.

### 3.5.7 FR-AUTH-05 - Email Change

User clicks Change → enters new email → verification link sent → confirmation message → email updated only after link is clicked.

### 3.5.8 FR-AUTH-06 - Single Active Session

One active session at a time. A new login invalidates the previous session.

### 3.5.9 FR-AUTH-07 - Account Lockout

5 consecutive failed logins → account locked for 15 minutes. Email notification is sent about failed attempts.

### 3.5.10 FR-AUTH-08 - ToS Acceptance

Click-wrap agreement (checkbox or 'I Agree' button - no pre-checked boxes) before any AI chatbot access. Acceptance is affirmative, timestamped, and logged. Directory, profiles, and informational pages do not require ToS acceptance. The ToS frames the platform as a connector / facilitator, not a source of medical guidance. Guest ToS acceptance is re-prompted when a guest session expires (see FR-CHAT-14).

### 3.5.10 FR-AUTH-09 - ToS Acceptance Audit Log

Every ToS acceptance event is persisted to a dedicated tos_acceptances audit table with the following fields: user ID (for registered users) or session token (for guests), ToS version identifier, acceptance timestamp (UTC), IP address, user agent string, and acceptance method (checkbox click vs. 'I Agree' button). Records for registered users are retained for the account lifetime plus the legal retention period per jurisdiction. Records for guest sessions are retained for the duration of the session only and purged on session expiry. The audit log is append-only- existing records cannot be modified or deleted except via scheduled retention purge. This log satisfies PHIPA and HIPAA consent-record requirements.

### 3.6.7 FR-AUTH-10 - Password management

Registered users can change their password from the profile page. The user must enter their current password to authenticate the request, followed by the new password and a confirmation of the new password. The system validates that the current password is correct and that the new password meets security requirements (minimum length, complexity rules) before applying the change. A confirmation email is sent to the registered address notifying the user that their password has been updated. If the current password is entered incorrectly, the change is rejected and an error message is displayed.

## 3.6 Patient Account

### 3.6.1 FR-PAT-01 - Booking Entry Points

Book from the provider profile page or from an inline chatbot card. For providers with multiple clinic locations, the patient must select a branch before proceeding to the booking form. On the profile page, branch selection happens via the sidebar selector (FR-PROF-10). From a chatbot card, branch selection happens via an intermediate step before the booking form opens.

### 3.6.2 FR-PAT-02 - Guest Booking

Booking is available without a full account - email and phone verification are sufficient. A guest booking requires the user to acknowledge the Privacy Policy via a single inline checkbox on the booking form (see FR-PAT-03).

### 3.6.3 FR-PAT-03 - Booking Form

The booking form displays the selected clinic branch (name + address) as a read-only field at the top. The branch is determined by the entry point (FR-PAT-01) and cannot be changed within the form - to switch branches, the patient returns to the previous step. The selected branch is persisted with the booking record.

| **[REQUIRES LEGAL CONFIRMATION]** Exact wording of the inline Privacy Policy acknowledgement is subject to legal review. The obligation itself - that the user acknowledges data sharing with the provider - is a confirmed product requirement. |
| --- |

### 3.6.4 FR-PAT-04 - Booking History

Authenticated users view and cancel past bookings from the My Bookings tab and profile page. Cancellation is subject to the window defined in FR-PAT-05

### 3.6.5 FR-PAT-05 -  Booking Cancellation Window

A booking may be cancelled online only when the current server time is more than the configured cancellation window before the appointment start time. The same rule applies uniformly to registered users and guests, and across all cancellation entry points: the My Bookings tab, the patient profile page, the secure cancellation link in the guest confirmation email, and the cancellation link in the registered-user confirmation email. Enforcement is performed server-side; disabling the control in the UI is presentation only, and the API must reject any cancellation submitted within the cutoff window and return a structured error.

**[TBD] Default value: 24 hours. Pending client confirmation. **

### 3.6.6 FR-PAT-06 - Cancellation Window Configurability

### The cancellation window is a single global value, expressed in hours, editable by the Super Admin from platform settings. For MVP there is one value for the entire platform - no per-provider, per-branch, or per-specialty overrides. A change takes effect immediately on the next cancellation evaluation, with no deployment required. The value is stored alongside other admin-tunable settings such as the guest chatbot message limit defined in FR-CHAT-14.

### 3.6.7 FR-PAT-07 - Cancellation Control Behaviour in the UI

### The "Cancel appointment" control is rendered for every non-completed booking. It is enabled while the appointment is still further away than the configured cancellation window, and disabled once the appointment moves inside that window. In the disabled state, an inline message replaces the action: "This appointment can no longer be cancelled online. Please call the clinic directly," followed by the clinic's phone number. The phone shown is the Twilio-tracked number if the provider uses call tracking, and the listed clinic phone otherwise.

### 3.6.8 FR-PAT-08 -  Cancellation Deadline Communicated in the Confirmation Email

### Both the registered-user booking confirmation email (FR-NOTIF-01) and the guest booking confirmation email (FR-NOTIF-09) must state the latest moment at which the patient can still cancel online, phrased along the lines of "You can cancel this appointment online until [date and time]." The deadline is computed at the time the email is sent as the appointment start time minus the current cancellation window, and is shown in the patient's local timezone.

### 3.6.9 FR-PAT-09 -Recording a Cancellation and Notifying the Provider

### A successful cancellation must persist the cancellation timestamp on the booking record, send the provider cancellation notification email defined in FR-NOTIF-10 (containing the patient name, the original appointment date and time, and the cancellation timestamp), and release the corresponding slot in the connected Google or Microsoft Calendar for the branch, as per FR-PROV-22 and FR-PROV-23.

### 3.6.10 FR-PAT-10 - Patient Profile

Personal Information: first name, last name, DOB. Contact Details: email (verification-based change per FR-AUTH-05), phone. Location is NOT stored in the profile - it is dynamically determined per session via IP / browser geolocation (FR-GEO-01). Save Changes button with confirmation feedback.

### 3.6.11 FR-PAT-11 - Bookmarks

Registered users bookmark providers. Bookmarked providers appear in the Bookmarked tab in the directory. Unauthenticated → redirect to sign-up.

### 3.6.12 FR-PAT-12 - Guest Booking Management

Guest bookings are managed via email. A confirmation email with a secure cancellation link is sent on submission. The cancellation page is session-token-protected. Booking data is not persisted in a user account (since there is none).

### 3.6.13 FR-PAT-13 - Account Deletion

Registered users request deletion from the profile page. Deletion: removes personal data (name, email, phone), anonymises bookings ('Deleted User' - retained for billing/audit), deletes bookmarks, deletes chat history. Confirmation email is sent before processing. The action is irreversible.

| **[TBD]** Exact data retention period after deletion pending legal consultation. |
| --- |

## 3.7 Provider Portal

### 3.7.1 FR-PROV-01 - Account Creation

Scraped providers exist as profiles without accounts. Providers can self-sign-up via the 'Become a Provider' page → admin review → approved before going live. Admin can also manually create provider accounts.

***[MVP scope clarification]**** all provider registrations are individual-provider registrations. A clinic owner / manager / director registers as an individual provider (using their own name and credentials) and adds their clinic(s) as locations under their account. Standalone clinic-entity registration (FR-PROV-24) is deferred — clinics that wish to onboard multiple doctors under a single managed entity will do so manually with admin assistance until the clinic-as-entity flow ships. *

### 3.7.2 FR-PROV-01a - Self-Signup Form

Fields: Provider Name (required), Clinic Name (required), Specialty (required), Location/Address (required), Email (required), Phone (required), Password (required). Notice: 'Provider accounts require admin approval before going live.' Default tier upon approval: Free.

| **[TBD]** Upgrade flow (Tier 1 → 2) requires further definition: where the upgrade CTA lives in the UI, whether the tier switch is immediate or end-of-billing-cycle. |
| --- |

### 3.7.3 FR-PROV-02 - Multiple Clinic Locations

A provider may have multiple clinic locations (branches) associated with their account. All locations are stored in the database under a single provider entity. In search results, a multi-location provider is represented by a single card (not duplicated per location). The card displays the location nearest to the user (or the primary location if user geolocation is unavailable). On the provider profile page, all locations are listed as separate branch entries, each showing its own address, hours of operation, contact info, and booking availability.

### 3.7.4 FR-PROV-03 - Provider Rating Visibility

Providers can see their own aggregated rating and reviews on their dashboard.

### 3.7.5 FR-PROV-04 - Provider Login

Providers log in with credentials or using OAuth (after approval and OAuth connection per FR-PROV-17).

### 3.7.6 FR-PROV-05 - Dashboard Access (Tier-Based)

Dashboard tabs are determined by tier:

- **Free:** Account + My Clinics only.
- **Enhanced:** Overview (analytics), Calendar, Portal, My Clinics, Account. The Leads tab is additionally shown if the provider has opted into the pay-per-lead add-on; otherwise it is hidden.

### 3.7.7 FR-PROV-06 - Provider Navigation

When the provider logs in, navigation switches to tier-appropriate tabs (see FR-PROV-05). A 'Provider' badge appears next to the logo. Login/Sign Up controls are replaced with Log Out.

### 3.7.8 FR-PROV-07 - Overview Tab

The Overview tab shows stat cards for Profile Views, AI Impressions, and Website Click-throughs to all Enhanced providers. Enhanced providers who have opted into the pay-per-lead add-on additionally see Total Leads, Visits, Calls, and Bookings cards, a monthly performance chart, a recent-leads table, and a lead-pricing breakdown.

### 3.7.9 FR-PROV-08 - Leads Tab (Tier 3 Only)

Visible only to Enhanced providers who have opted into the pay-per-lead add-on. Outstanding Balance card with Pay Now button (Stripe), View Invoice button. Billing Summary (This Month / Last Month / Total Spent with lead counts). Full leads table: Date, Lead Type, User, Status, Amount.

### 3.7.10 FR-PROV-09 - Calendar Tab (Enhanced)

Booking calendar with events, scoped per clinic branch. If the provider has multiple branches, the Calendar tab includes a branch switcher at the top — the provider views and manages availability for one branch at a time. Providers can confirm or decline appointments for the currently selected branch.

### 3.7.11 FR-PROV-10 - My Clinics Tab (All Tiers)

Accordion list of all provider locations. Collapsed card: avatar (initials or uploaded photo), clinic name, address, insurance count badge, admin review status. Expanded card:

- **All Tiers: **Photo upload, 8 editable fields (Clinic Name, Specialty, Address, City/State, Phone, Hours, Email, Website), multi-select insurance picker, Save / Remove Clinic. 'Add Clinic' button.
- **Enhanced Only:**** **Gallery uploads (before/after images, clinic tour), amenities selection.

All edits require admin approval before going live.

### 3.7.12 FR-PROV-11 - Portal Tab (Enhanced)

Scheduling configuration: working days (toggle per day), working hours (start/end dropdowns), appointment duration, booking mode (calendar / request only / disabled). Changes require admin approval.

### 3.7.13 FR-PROV-12 - Account Tab (All Tiers)

Account Information: first name, last name, phone. Email Address: read-only with verification-based change (FR-AUTH-05). Password: current/new/confirm with mismatch validation. Payment Method (Enhanced) : card preview (brand, last 4, cardholder name, expiry), Update Card form, 'Secured by Stripe' label. Current tier display with upgrade option.

| **[TBD]** Tier upgrade/downgrade flow not fully defined. Needed: (a) UI for viewing current tier and upgrade options; (b) upgrade path (Free → Enhanced) ; (c) downgrade handling (impact on existing bookings/gallery/amenities); (d) timing of switch. |
| --- |

### 3.7.14 FR-PROV-13 - Monthly Reports

Monthly report email to Enhanced providers who have opted into the pay-per-lead add-on.

### 3.7.15 FR-PROV-14 - Provider Notifications

Email notifications for new leads, bookings, and profile updates.

### 3.7.16 FR-PROV-15 - Calendar Integrations

Google Calendar and Microsoft Calendar integrations are configured per clinic branch. A provider may connect a different calendar to each branch, or leave some branches without a connected calendar. If a branch has no connected calendar → bookings at that branch default to request-form submission. Calendar connection state is managed in the My Clinics tab (FR-PROV-10) per branch.

### 3.7.17 FR-PROV-16 - CRM Integrations

| **[POST-MVP]** Third-party CRM calendar integrations deferred. |
| --- |

### 3.7.18 FR-PROV-17 - OAuth Connection

After admin approval, providers connect Google / Apple OAuth from the Account tab. Connected/disconnected status is displayed. OAuth login is available only post-approval and post-connection.

### 3.7.19 FR-PROV-18 - Scraped Profile: Suggest Edit / Request Removal / Claim

Each scraped profile page displays:

- 'Suggest an Edit' button → form for corrections (name, address, phone, specialty, etc.) → admin review queue.
- 'Request Removal' button → form for removal request → admin review queue.
- 'Claim This Profile' button → provider registers account → system matches by phone/email → admin verifies → profile link to a new Free account .
- 'Report Inaccurate Listing' button visible to any visitor → patients can flag profiles that appear to be out-of-date (clinic closed, number changed, etc.) → admin review queue → flagged profiles are prioritised for re-scraping.

Disclaimer on all scraped profiles: 'Profile data sourced from public records.'

| **[REQUIRES CLIENT DISCUSSION]** Is the full claim flow (register → match → admin verify →link to a \ Free account) in MVP scope, or only Suggest Edit + Request Removal for MVP, with the full claim flow post-MVP? |
| --- |

### 3.7.20 FR-PROV-19 - Subscription Tiers (Summary)

MVP has two tiers: **Free** and **Enhanced**. Growth Partner (Custom) is out of MVP scope.

- **Free** — $0 forever. Basic listed profile, claim and limited editing under admin approval, standard search visibility, one staff/doctor profile. No badge, no media, no on-platform booking, no lead tracking, no billing.
- **Enhanced** — $99/yr launch promo, $299/yr list, billed annually via Stripe, renews at list price, cancel anytime, no contract. Includes everything in Free, plus priority placement in AI recommendations, Approved Provider badge (usable on provider's own site/ads; does not imply credential verification), photos/video/clinic tour, up to ten staff or doctor profiles per account across all branches, booking and inquiry form via Google/Microsoft Calendar with request-form fallback (FR-PROV-22, FR-PROV-23), analytics dashboard, global and local exposure, and optional opt-in pay-per-lead add-on for high-intent leads.

Both prices are Super-Admin-editable, so promos change without a release. Renewal messaging always cites the list price ("Renews at $299/year"). Badge granted automatically on entering Enhanced, removed on downgrade or lapse.

**Ranking across AI and directory: **Enhanced → Free → Scraped.

**Deferred post-launch:** Growth Partner tier, custom pricing, dedicated account management, analytics beyond the Enhanced dashboard, medical tourism exposure as a paid feature, co-marketing, early feature access, unlimited locations.

### 3.7.21 FR-PROV-20 - Duplicate Profile Detection

On signup, the system checks for existing scraped profiles using phone and email. If a match is found → the system presents the profile and prompts 'Is this your profile?' for manual confirmation. No auto-matching. Soft deletes only.

| **[TBD]** Exact matching logic and unresolved-duplicate handling pending dev-team confirmation. Full walkthrough pending client review. |
| --- |

### 3.7.22 FR-PROV-21 - Doctor Card Management

Clinics create and manage doctor card records from the dashboard. Each card: name, photo, specialisation, description. Doctors do not need separate logins. The clinic owns all data and receives all leads. The clinic may optionally connect an individual calendar per doctor card. Doctors with individual calendars are excluded from the general clinic pool. A doctor operating an independent private practice must register as a separate provider (separate profile, leads, billing).

### 3.7.23 FR-PROV-22 - General Clinic Calendar (Layer 1)

Every clinic has a general booking calendar as a default option. The general pool contains all doctor cards without individual calendars. If all doctors have individual calendars, the general calendar remains as a fallback.

### 3.7.24 FR-PROV-23 - Individual Doctor Calendar (Layer 2)

Optional per doctor card. Google or Microsoft Calendar. When connected: users see that doctor's specific availability, leads flow to the clinic, and the doctor is excluded from the general pool. One active calendar per card. Disconnecting returns the doctor to the general pool.

| **[TBD]** Doctor-to-clinic linking for scraped (unregistered) clinics is an open design question. No party exists to confirm the association, and not all sources provide doctor-clinic relationships. Pending client discussion. |
| --- |

### 3.7.24 FR-PROV-24 - Clinic-as-Entity Registration [Nice-to-have, deferred]

A separate registration flow for clinics as standalone entities (rather than as locations under an individual provider account). In this flow, a clinic administrator (e.g., clinic manager or owner) registers the clinic itself, then adds individual doctors to it. Each doctor under such a clinic is represented as a display-only profile (no separate account, no separate login) tied to the clinic entity.  This is distinct from the MVP model (FR-PROV-01a, FR-PROV-02), in which all providers register as individuals with one or more clinic locations attached to their personal account. The clinic-as-entity model is reserved for a future release once the MVP individual-provider flow is validated in production.

**3.8 Facilitator Portal**

### 3.8.1 FR-FAC-01 - Facilitator Onboarding

Facilitators are onboarded manually by the admin team or via an admin-generated registration link. There is no public self-signup in the main registration flow. A separate login portal is used. Two facilitator types are identified: (1) independent/freelance with partner clinics across regions; (2) facilitators representing a specific hospital.

| **[TBD]** Registration-link type: (a) per-email invite link, or (b) shared registration URL for any facilitator candidate (admin approval still required)? |
| --- |

### 3.8.2 FR-FAC-02 - Backend-Only

Facilitators are not displayed to end users as a category or entity.

### 3.8.3 FR-FAC-03 - Facilitator Navigation

Tabs: Overview, Leads, Analytics, Account. A 'Facilitator' badge appears next to the logo. Login/Sign Up controls are replaced with Log Out.

### 3.8.4 FR-FAC-04 - Overview Tab

Stat cards: Total Leads, New, Converted, Conversion Rate. Recent-leads table with quick view. Click a lead → opens detail in the Leads tab.

### 3.8.5 FR-FAC-05 - Leads Tab

Full leads table: sortable columns (Date, Name, Procedure, Country, Status, Location), filters (status, procedure, search), lead-detail panel (name, email, phone, procedure, country, DOB, gender, location). Status flow: New → Contacted → Converted → Closed.

### 3.8.6 FR-FAC-06 - Analytics Tab

Monthly conversion chart, status distribution breakdown, top requested destinations (countries with progress bars), top requested procedures (with progress bars).

### 3.8.7 FR-FAC-07 - Account Tab

Account Information (first name, last name, phone). Email (verification-based change per FR-AUTH-05). Password (change flow). No Payment Method section - billing is manual.

### 3.8.8 FR-FAC-08 - OAuth Connection

After account approval, the facilitator connects Google / Apple OAuth from the Account tab. Connected/disconnected status with connect/disconnect buttons.

### 3.8.9 FR-FAC-09 - Shared Lead Audit Dashboard

Shared dashboard for Hospital.com team + assigned facilitator. Lead info, status, conversion tracking for manual billing reconciliation.

### 3.8.10 FR-FAC-10 - Facilitator Billing

Manual billing for MVP, handled by the Hospital.com team. No automated invoicing.

| **[POST-MVP]** Automated facilitator invoicing planned for Phase 2. |
| --- |

## 3.9 Lead Tracking and Billing

### 3.9.1 FR-LEAD-01 - Lead Types

Three lead types: (1) website visit — unique user click to a provider's external site; (2) phone call over 30 seconds; (3) booking. Each type triggers a charge to Enhanced providers who have opted into the pay-per-lead add-on.

### 3.9.2 FR-LEAD-02 - Configurable Pricing

Each lead type has a different charge amount, configurable per Enhanced provider on the pay-per-lead add-on.

### 3.9.3 FR-LEAD-03 - Billing Scope

Only Enhanced providers who have opted into the pay-per-lead add-on are charged for leads. Free, Scraped, and Enhanced providers without the add-on receive free traffic with no lead billing.

### 3.9.4 FR-LEAD-04 - Referral Tracking

URL parameters are appended to outbound links to track the referral source.

### 3.9.5 FR-LEAD-05 - Call Tracking (Enhanced + Pay-Per-Lead Add-On )

Twilio: dedicated tracking numbers assigned to Enhanced providers who have opted into the pay-per-lead add-on, call forwarding to the actual number, duration recording. Calls over 30 seconds are classified as leads.

### 3.9.6 FR-LEAD-06 - Monthly Invoicing

Auto-generated monthly invoice per Enhanced provider on the pay-per-lead add-on, based on accumulated leads.

### 3.9.7 FR-LEAD-07 - Payment Processing

tripe handles two billing models: (1) Enhanced subscription without the pay-per-lead add-on — Stripe Subscriptions only (recurring annual subscription); (2) Enhanced subscription with the pay-per-lead add-on — Stripe Subscriptions plus Stripe Invoicing for monthly per-lead invoices.

### 3.9.8 FR-LEAD-08 - Lead Export

Admin can export lead data per provider.

### 3.9.9 FR-LEAD-09 - Free Traffic

Free, Scraped, and Enhanced providers without the pay-per-lead add-on receive free traffic with no billing. Free profiles receive a meaningfully smaller share of free traffic than Enhanced by design, to preserve the upgrade incentive.

### 3.9.10 FR-LEAD-10 - Deduplication

Website-visit leads are deduplicated per user per provider per 24-hour rolling window. Multiple visits from the same user (session token for guests, user ID for registered) to the same provider's external site within 24 h count as one lead. Phone and booking leads are NOT deduplicated - each qualifying call and each booking is a separate lead.

## 3.10 Admin Panel

### 3.10.1 FR-ADMIN-01 - Super Admin Permissions

Super Admin has full platform access, including financial settings, invoice amounts, tier management, lead-pricing configuration, and all provider/facilitator management actions.

### 3.10.2 FR-ADMIN-02 - Manager Permissions

Manager has full platform access EXCEPT financial settings and invoice configuration. Financial settings pages are hidden from the Manager navigation and all financial API endpoints return 'access denied' for Manager-role requests.

### 3.10.3 FR-ADMIN-03 - Change Provider Tier

Admin can change a provider's tier (Free ↔ Enhanced) from the provider detail view. The change is immediate and affects: billing model, dashboard access, Approved Provider badge, and search-ranking priority. A confirmation dialog is shown before the change is applied.

### 3.10.4 FR-ADMIN-04 - Create / Deactivate Provider Accounts

Admin can manually create a provider account (e.g., for a partner onboarded out-of-band) and can deactivate any existing provider account. Deactivation removes portal access and hides the provider from directory search; data is retained per retention policy (soft delete).

When deactivating a provider with pending or confirmed bookings, the confirmation modal displays the count of affected bookings and offers three options: (a) cancel all affected bookings and send cancellation notifications to patients automatically, (b) keep bookings as-is and allow the provider to complete them before the deactivation takes effect, (c) export the affected bookings list for manual handling. The option chosen is logged in the admin audit log. The default in the modal is option (a) - cancel and notify - as the safest patient-facing default.

### 3.10.5 FR-ADMIN-05 - Approve / Reject Self-Signup Applications

Admin reviews self-signup provider applications from a dedicated queue. Each application shows submitted fields plus any matched scraped profile. Approving the application activates the account at the default tier (Free) and triggers an approval email (FR-NOTIF-10). Rejecting triggers a rejection email with optional admin reason.

### 3.10.6 FR-ADMIN-06 - Facilitator Account Management

Admin can create and deactivate facilitator accounts and generate registration links (see FR-FAC-01). Facilitator accounts can be set to active or suspended from the admin view. Deactivating a facilitator stops new lead assignment but preserves historical lead data for reconciliation.

### 3.10.7 FR-ADMIN-06a - Facilitator Signup Notification

When a facilitator completes signup via the admin-provided link, an email notification is sent to all Super Admin and Manager accounts. The notification contains applicant details and a direct link to the admin review queue.

### 3.10.8 FR-ADMIN-07 - Lead Filtering and View

Admin can filter all consultation-form leads by location, specialty, period, and provider. A dedicated view shows all unassigned leads in the system. Each lead is clickable to a detail panel with submitted form fields.

### 3.10.9 FR-ADMIN-07a - Lead Assignment and Reassignment

Admin assigns each unassigned lead to a facilitator, matching by procedure type and region. Assigned leads immediately appear in the facilitator dashboard. Admin can reassign a lead to a different facilitator at any time; the previous assignment is audit-logged and the receiving facilitator sees the lead in their queue.

### 3.10.10 FR-ADMIN-08 - User Query Access

| **[POST-MVP]** Admin access to individual user search queries tied to user ID deferred. Increases compliance obligations significantly. |
| --- |

### 3.10.11 FR-ADMIN-09 - AI User Summaries

| **[POST-MVP]** User analytics with AI-generated summaries / flags deferred pending health-data storage enablement and legal sign-off. |
| --- |

## 3.11 Geo and Compliance

### 3.11.1 FR-GEO-01 - Location Detection

Three-tier detection: (1) browser geolocation (requires user permission); (2) IP-based fallback; (3) 'Select your region' page (US / Canada) if neither resolves. Location is not stored in the user profile - it is determined dynamically per session.

Chatbot behaviour on location: the chatbot does not push for the user's city or street-level location unprompted. When browser geolocation or IP detection succeeds, the chatbot phrases provider recommendations as 'near you' rather than stating the detected city verbatim, to avoid feeling invasive to less tech-savvy users.

### 3.11.2 FR-GEO-02 - Quebec Detection and Blocking

If browser geolocation or IP resolves to Quebec, the user is blocked from the platform and shown an explanation page describing current regional availability. The check runs on every page load. A French-language fallback page is NOT provided in MVP (see FR-GEO-07).

### 3.11.3 FR-GEO-04 - Quebec Excluded from Filters

When a user selects Canada via the region selector, Quebec is not present in the province/city dropdowns. Quebec-based providers (if present in scraped data) are also excluded from directory search results and AI chatbot recommendations for Canadian users.

### 3.11.4 FR-GEO-03 - US-Only Insurance Filter

Insurance filters in the directory (FR-DIR-07), provider profiles (FR-PROF-06), and AI-Mode search are US-only. For detected or region-selected Canadian users, all insurance-filter UI is hidden entirely - not merely disabled.

### 3.11.5 FR-GEO-05 - Location-Driven Defaults

Detected or selected location is used to: pre-fill location input fields, apply regional filters (e.g., Canadian insurance providers hidden in US view), set a default search radius based on population density, and determine provider ordering by proximity to the user.

### 3.11.6 FR-GEO-06 - English Only

The platform is English only for MVP.

### 3.11.7 FR-GEO-07 - French / Quebec

| **[POST-MVP]** French/Quebec version deferred. |
| --- |

### 3.11.8 FR-GEO-08 - HIPAA Compliance

Staged jurisdiction-by-jurisdiction approach. Launch is limited to confirmed jurisdictions only. HIPAA is a security and governance standard, not a geographic one - deployment on AWS regions that support BAAs satisfies infrastructure-level requirements. A dedicated server per state is NOT a requirement. Full gap analysis is pending with US counsel, with focus on whether chatbot conversations (symptom descriptions) constitute PHI and what BAAs are required.

### 3.11.9 FR-GEO-09 - PHIPA Compliance (Ontario)

Ontario is the first launch jurisdiction. Applicable legislation: PHIPA (2004), Regulated Health Professions Act (1991), Medicine Act (1991), Consumer Protection Act (2002), applicable College by-laws. PHIPA compliance centres on lawful authority to collect PHI (addressed in the Privacy Policy), minimisation of retained data, defined retention periods, contractual safeguards with third-party processors, meaningful user consent, and appropriate technical / organisational / contractual safeguards (encryption, access controls, audit logging, incident response). Privacy officers must be designated before Ontario launch.

## 3.12 Data and Scraping

### 3.12.1 FR-DATA-01 - Local Provider Sources

Confirmed sources: (1) Google Business Profiles, (2) ZocDoc, (3) RateMDs, (4) Yelp (yelp.com and yelp.ca), (5) Healthgrades.

Field-level prioritisation: for each profile field, the system scrapes data across all available sources where that field exists and then selects the highest-priority non-empty value per the source-priority map in FR-DATA-14 through FR-DATA-29. Fallback sources are consulted when the primary source returns no value for a given profile.

### 3.12.2 FR-DATA-02 - International Sources

Bookimed (primary - verified/certified clinics only). Supplementary: Whatclinic, Medical Departures, other public directories.

### 3.12.3 FR-DATA-03 - Canadian Provider Coverage

Canadian providers are covered by the same scraping pipeline as US providers (FR-DATA-01), with Yelp.ca and RateMDs as the primary Canadian-specific sources and Google Business Profiles as the geographic backbone.

### 3.12.4 FR-DATA-04 - International Clinic and Facilitator Data

International clinic data is sourced from Bookimed (FR-DATA-02) as the primary feed, supplemented by Whatclinic and Medical Departures. Facilitator records are NOT scraped - facilitators are onboarded manually by admin (FR-FAC-01).

### 3.12.5 FR-DATA-05 - Primary Matching Keys and Source of Truth

ZocDoc is treated as the source of truth for US providers owing to the presence of NPI numbers and structured clinical data. Primary matching keys across all sources are phone number and email. On provider self-signup, the system checks for existing scraped profiles by matching keys and prompts 'Is this your profile?' - no auto-linking. All deletions are soft (retained for audit).

| **[REQUIRES CLIENT DISCUSSION]** Full walkthrough of the deduplication approach pending client review. |
| --- |

### 3.12.6 FR-DATA-05a - Cross-Platform Scraping and Field Fallback

For each profile field the system scrapes data across ALL available sources where that field exists, not only the top-priority source. When multiple sources return non-empty values, the highest-priority source per the map in FR-DATA-14 through FR-DATA-29 is selected. Fallback sources are used when the primary source has no value for a given provider.

### 3.12.7 FR-DATA-06 - Auto-Fill Profiles from Scraped Data

Scraped data auto-fills provider and clinic profiles without manual intervention. Profiles missing both contact info AND location coordinates are skipped entirely - they are not added to the directory.

### 3.12.8 FR-DATA-07 - Scraping Cadence (Two Tracks)

Scraping runs on two independent schedules:

- Hard profile data (name, address, phone, email, specialty, education, about text): refreshed on a lower frequency (approximately annual), with priority refresh for high-traffic profiles identified via internal visit analytics.
- Review ratings and review counts: refreshed monthly to keep the rating display current, since reviews change significantly over shorter windows than profile details.

| **[REQUIRES CLIENT DISCUSSION]** Exact refresh frequencies for hard data vs. reviews and the prioritisation rules for high-traffic profiles pending final client confirmation. |
| --- |

### 3.12.9 FR-DATA-08 - Profile Lifecycle: Unverified and Hidden

If a previously scraped profile is not found during 1 refresh cycle → flagged 'Unverified' and displayed with a muted state in the directory. Not found for 2 consecutive cycles → automatically hidden from search and directory. Admin has a dedicated view for hidden profiles with actions to restore or permanently delete. Photo scraping is restricted to Google Business Profiles only; photos from ZocDoc, RateMDs, and similar platforms are NOT scraped since those may be creator-owned uploads under each platform's terms.

### 3.12.10 FR-DATA-08a - User-Flagged Profiles for Priority Re-Scrape

When a user flags a profile via the 'Report Inaccurate Listing' button (FR-PROV-18), the profile is added to a priority re-scrape queue regardless of the normal cadence. Flagged profiles show a 'Pending verification' banner until the next refresh completes or an admin reviews the flag.

**FR-DATA-08b - Scraper Scope Boundary **

The scraper operates exclusively on unclaimed profiles (profiles with no associated provider account). Once a profile is claimed by a provider (FR-PROV-18) and linked to a provider account (Free or Enhanced), it becomes fully owner-managed: the scraper no longer reads, overwrites, or refreshes any field on that profile on subsequent cycles. At claim time, the scraper marks the source record as "claimed - excluded from future scrapes" to prevent re-processing. If the same provider later appears on a new source URL (e.g., moved to a different platform), the scraper does not re-link automatically - any such change is handled through the provider's own dashboard edits or an admin action. This boundary applies to all profile fields including reviews and ratings: after claim, the aggregated rating reflects only native reviews submitted on Hospital.com (FR-DIR-13) plus the frozen snapshot of scraped ratings at the time of claim. The scraped-rating snapshot is displayed with a timestamp ("Historical rating - last updated X") until enough native reviews accumulate to replace it*** (threshold configurable, suggested default: 5 native reviews).***

### 3.12.11 FR-DATA-09 - AI-Reworded Descriptions

All scraped descriptions are reworded using AI before display. No verbatim copying. Scrape from 2–5 platforms per provider; AI generates a single unique description per provider. Scope is cost-dependent: if within a few thousand dollars → all profiles. If tens of thousands → top 10–50% by search volume, rest get a 'Coming soon' placeholder.

| **[REQUIRES CLIENT DISCUSSION]** Cost estimate pending from dev team. |
| --- |

### 3.12.12 FR-DATA-10 - Verbatim Display of Star Ratings

Aggregated star ratings and review counts from scraped sources may be displayed verbatim (e.g., '4.7 ★ · 312 reviews'). Numeric ratings and counts do not trigger copyright concerns because they are facts, not creative expression.

### 3.12.13 FR-DATA-11 - No Verbatim Reviews; Summaries Only

Individual scraped review text is NOT reproduced verbatim anywhere on the platform. Review content is surfaced only as AI-generated summaries (FR-DIR-12) or as aggregated rating metrics (FR-DATA-10). Provider profiles display 'Coming Soon' or summary placeholders for providers absent from review sources.

### 3.12.14 FR-DATA-12 - Review Summary Strategy

Two approaches under evaluation: (1) Google Maps API 'Atmosphere' summaries (~$32K for 3M clinics) with AI fallback; (2) scrape all reviews + AI summaries from the full corpus. For non-contracted providers at MVP, placeholder summaries derived from rating score are acceptable.

| **[REQUIRES CLIENT DISCUSSION]** Final approach pending cost comparison. Option (2) may yield higher quality for providers with many non-Google reviews. |
| --- |

### 3.12.15 FR-DATA-13 - Fingerprint Tracking

| **[POST-MVP]** IP, browser, OS, device, bot/VPN detection. Feasibility confirmed. Deferred to Phase 2 pending legal review on storable data per region. |
| --- |

### 3.12.16 FR-DATA-14 through FR-DATA-29 - Profile Field Sources

Detailed field-by-field sourcing for specialist and clinic profiles.

#### Specialist Profile Fields

- **Identity & Credentials (FR-DATA-14): **Full Name, Photo, Gender, NPI, Phone, Email, Experience, Education, Certifications, Specialties, Subspecialties. Primary sources: Healthgrades, ZocDoc.
- **Professional Background (FR-DATA-15): **Bio / About, Care Philosophy, Clinical Interests, Academic Roles, Awards. All subject to AI reword (FR-DATA-09).
- **Clinical Scope (FR-DATA-16): **Conditions Treated, Procedures, Visit Reasons, Specialty Tags. SEO-critical.
- **Affiliations (FR-DATA-17): **Clinic Associations, Hospital Affiliations, Medical Groups.
- **Insurance (FR-DATA-18): **Accepted plans. ZocDoc primary (most up-to-date).
- **Languages (FR-DATA-19): **Languages Spoken.
- **Reviews (FR-DATA-20): **Overall Rating, Review Count, summaries. Subject to FR-DATA-10 / 11 rules.
- **Availability (FR-DATA-21): **Next Available, Appointment Types, Telehealth.

#### Clinic Profile Fields

- **Core Business (FR-DATA-22): **Name, Logo, Address, Phone, Email, Website, Geo Coordinates.
- **Operations (FR-DATA-23): **Hours, Walk-in, Booking Methods, Telehealth.
- **Facility Details (FR-DATA-24): **Photos (Google Business Profiles only), Amenities, Cleanliness, Wait Time.
- **Services (FR-DATA-25): **Categories, Procedures, Equipment.
- **Staff (FR-DATA-26): **Provider List, Roles, Profile Links (for doctor-to-clinic linking).
- **Insurance (FR-DATA-27): **Accepted plans, Payment Methods, Billing Notes.
- **Reviews (FR-DATA-28): **Facility-specific ratings and summaries.
- **SEO (FR-DATA-29): **Categories, Keywords, Service Area.

## 3.13 Notifications

### 3.13.1 Booking Notifications

- **FR-NOTIF-01: **Booking confirmation email to user.
- **FR-NOTIF-02: **Booking notification email to provider.
- **FR-NOTIF-03: **Reminder email 24 h before appointment. If booked < 24 h in advance, sent immediately.
- **FR-NOTIF-09: **Guest booking confirmation email with secure cancellation link.
- **FR-NOTIF-10: **Cancellation notification email to provider (patient name, date/time, cancellation timestamp).

### 3.13.2 Provider & Facilitator Notifications

- **FR-NOTIF-04: **Monthly report email to Enhanced providers on the pay-per-lead add-on.
- **FR-NOTIF-05: **Invoice/charge confirmation email to Enhanced provider on the pay-per-lead add-on.
- **FR-NOTIF-06: **Profile edit approved/rejected email to provider.
- **FR-NOTIF-07: **Facilitator signup approved/rejected email.
- **FR-NOTIF-07a: **Provider signup approved/rejected email with login instructions if approved.
- **FR-NOTIF-11: **Review approved/rejected email to submitting user.
- **FR-ADMIN-06a: **Signup-application notification to all Super Admin and Manager accounts.

### 3.13.3 Subscription & Tier Notifications

- Subscription renewal reminder (Enhanced) - X days before annual renewal.
- Payment-failed notification (subscription or lead invoice).
- Tier upgrade/downgrade confirmation email.
- Profile-claim confirmation email (scraped → Free) .

| **[TBD]** Renewal reminder timing (e.g., 30 days, 7 days before) not defined. |
| --- |

### 3.13.4 FR-NOTIF-08 - SMS

| **[POST-MVP]** SMS notifications deferred to post-MVP. Email only for MVP. |
| --- |

# 4. Non-Functional Requirements

## 4.1 Performance

- Page load: ≤ 3 seconds on standard broadband (10 Mbps).
- API responses (excluding AI chatbot): ≤ 5 seconds.
- Directory search rendering: ≤ 2 seconds for up to 500 matching providers.
- AI chatbot: streaming begins within 5 seconds, full response within 10 seconds. Loading indicator if > 10 seconds.

## 4.2 Availability

Target: 99.5% uptime monthly (excluding scheduled maintenance). Maintenance: 02:00–06:00 ET, 24 h advance notice via email to providers and facilitators.

## 4.3 Security

- All data in transit: TLS 1.2+. All data at rest: AES-256.
- Passwords: bcrypt with minimum cost factor 12.
- API rate limiting: configurable requests per minute per IP.
- All admin actions logged: timestamp, user ID, action type.
- Access to stored chat data logged with full audit trail (user ID, timestamp, action) and reviewable by the information custodian.
- CORS restricted to authorised domains.
- Incident response plan documented and tested annually, covering breach notification workflows for both HIPAA (US) and PHIPA (Ontario).

## 4.4 Compliance

HIPAA (US) and PHIPA (Ontario) compliance per pending legal gap analysis. Audit logs are retained for a minimum of 6 years per HIPAA. Data residency is enforced per jurisdiction through the AWS Canada / USA split. Compliance is achieved via a combination of encryption, access controls, audit logging, incident response, BAAs, and minimisation of retained PHI - not via per-jurisdiction dedicated infrastructure.

## 4.5 Scalability

- Support 10,000 concurrent users (configurable) without degradation.
- Horizontal scaling of web servers and database read replicas.
- Scraping pipeline: up to 500,000 provider profiles per refresh cycle.

## 4.6 Browser Support

Latest two major versions of: Chrome, Firefox, Safari, Edge. No Internet Explorer.

## 4.7 Mobile Responsiveness

All user-facing pages are fully responsive: desktop (1280 px+), tablet (768–1279 px), mobile (320–767 px). Admin / provider / facilitator dashboards are optimised for desktop with basic mobile readability (not fully responsive for MVP).

## 4.8 Accessibility

WCAG 2.1 Level AA: keyboard navigation, screen-reader compatibility, 4.5:1 colour contrast, alt text for images, visible focus indicators.

## 4.9 Third-Party Dependencies

- Anthropic API - Claude Sonnet (primary, for AI Health Assistant: triage, symptom information, general health education).
- Anthropic API - Claude Sonnet (for provider/clinic search surfaces: Medical Tourism AI-Mode, Find Local Care AI-Mode, specialty-page AI search). Used only for query-to-provider matching, never for generating health information.
- Twilio (call tracking).
- Stripe (subscription billing + lead billing).
- Google Calendar API.
- Microsoft Calendar API.
- Google Maps API.
- Transactional email provider (e.g., SendGrid, AWS SES) with minimal health data in message bodies.

SLAs and uptime guarantees are documented per vendor. Fallback behaviours are defined in Section 5.7.

## 4.10 UX Safeguards for Destructive Actions

All destructive or high-impact admin and user actions require an explicit confirmation step before execution. Confirmation is implemented as a modal dialog that clearly describes the consequences of the action. The following actions are classified as destructive and MUST include confirmation:

- [ ] Provider tier change (1 ↔ 2 ↔ 3)- modal describes billing, dashboard access, and feature-level consequences of the switch.
- [ ] Provider account deactivation- modal lists count of active bookings affected.
- [ ] Facilitator account deactivation- modal lists count of open leads.
- [ ] Patient account deletion (FR-PAT-08)- double confirmation: in-app modal plus email confirmation link before actual deletion.
- [ ] Review or edit rejection by admin- modal prompts for optional rejection reasons.
- [ ] Permanent deletion of hidden scraped profile (FR-DATA-08).

Non-destructive but impactful actions (e.g., changing lead pricing for an Enhanced provider on the pay-per-lead add-on) display an inline confirmation toast after the change with an 'Undo' option active for 10 seconds.

# 5. External Interface Requirements

## 5.1 Anthropic API - Claude Sonnet (Primary Chatbot)

Powers the AI Health Assistant chatbot. The system prompt enforces no-diagnosis boundaries, controlled-act exclusions per RHPA s. 27(2), and disclaimer rules. Token management handles the model context window. Guest usage limits are tracked platform-side. A BAA with Anthropic is in place covering this usage.

## 5.2 Anthropic API - Claude Sonnet (Search Surfaces)

Powers the AI-Mode search on the Medical Tourism section, Find Local Care directory, and specialty / procedure subpages. Sonnet is selected for these surfaces because they perform lightweight matching (natural-language query → provider or clinic set) and never generate medical information or triage the user. This model choice reduces per-query cost substantially while remaining within a BAA-covered Anthropic deployment.

## 5.3 Twilio

Call tracking for lead attribution. Dedicated tracking numbers per Enhanced provider on the pay-per-lead add-on. Forwards calls to the actual number. Records call duration. Calls > 30 s count as leads. Data accessible in the admin dashboard and exportable.

## 5.4 Stripe

Handles two billing models:

- **Enhanced subscription:** Recurring annual subscription via Stripe Subscriptions API.
- **Enhanced pay-per-lead add-on (optional):** Per-lead usage-based invoicing via Stripe Invoicing. Monthly auto-generated invoices.

Provider credit cards are stored via Stripe. Stripe handles PCI compliance. Invoice records are accessible to Super Admin.

## 5.5 Google Calendar API

Syncs Enhanced provider availability. Reads available time slots and displays them during the booking flow. Creates a calendar event on booking. If not connected → request form.

## 5.6 Microsoft Calendar API

Identical to Google Calendar. Alternative for Outlook / Microsoft 365 users.

## 5.7 Google Maps API

Used for: (1) interactive map in the directory with pins and filter sync; (2) embedded map on profiles; (3) 'Get directions' deep links. Provider data comes from scraping, not from Maps API. The API is used for rendering only.

## 5.8 Fallback Behaviour

- **FR-EXT-01: **Claude API unavailable → 'Our health assistant is temporarily unavailable. Please try again or browse our provider directory.' Retry once before showing the error.
- **FR-EXT-02: **Google Maps unavailable → hide map panel, list-only view. Profile shows text address without the embedded map.
- **FR-EXT-03: **Stripe unavailable → 'Payment processing temporarily unavailable.' No charges attempted. Balance unchanged.
- **FR-EXT-04: **Calendar API fails → fallback to the request-appointment form.
- **FR-EXT-05: **Twilio unavailable → calls still forward via failover. If metadata is not received, the lead is not recorded and the admin is alerted via email.

# 6. System Constraints

- **SC-01: **Data storage - AWS Canada for CA users, AWS USA for US users. Encrypted at rest (AES-256) and in transit (TLS 1.2+). Both regions support BAAs.
- **SC-02: **English only. Quebec excluded via IP detection.
- **SC-03: **Location detection via IP / GPS for regional logic (insurance, Quebec block, pre-fill).
- **SC-04: **No SMS - email only for MVP.
- **SC-05: **No third-party CRM calendar integrations - Google and Microsoft Calendar only.
- **SC-06: **No automated facilitator payments - manual billing by the Hospital.com team.
- **SC-07: **Scraping dependency - data quality depends on external sources. Changes to source sites may require scraping-logic updates. All descriptions AI-reworded.
- **SC-08: **Health-related data (chatbot conversations, symptoms, triage outcomes) is stored in isolated data stores, separate from general profile data. Requires: explicit opt-in consent, RBAC, audit logging, breach notification, signed BAAs. Legal sign-off required per jurisdiction. Guest sessions do not persist.
- **SC-09: **Model selection - Claude Sonnet for the AI Health Assistant chatbot; Claude Sonnet for AI-Mode provider/clinic search surfaces. This split is a product-level constraint to manage operational costs.
- **SC-10: **No emoji in chatbot output. Visual emphasis uses bold / highlight styling only.
- **SC-11: **Per-state or per-province dedicated infrastructure is explicitly NOT required. The two-region AWS split (US / CA) is sufficient.

# 7. User Stories and Acceptance Criteria

## 7.1 Guest User Stories

### 7.1.1 US-G-01 - Ask Health Question

*As a guest user, I want to type a health question into the chatbot so that I can receive general health information.*

**Acceptance: **The chatbot returns a response within 5–10 s. The persistent disclaimer is visible below the chat input. ToS acceptance is required before the first interaction (FR-AUTH-08). No login required. No emoji in the response.

### 7.1.2 US-G-02 - Emergency Alert

*As a guest user, I want to see a 911 alert if I describe an emergency.*

**Acceptance: **Emergency keywords detected → 911 prompt with immediate steps displayed before any other content. No provider cards or suggestions shown in the emergency response.

### 7.1.3 US-G-03 - Browse Directory

*As a guest user, I want to browse the provider directory without logging in.*

**Acceptance: **Directory loads with filters (specialty, city, insurance, sort). Profiles are accessible. Map with pins is rendered. All without authentication.

### 7.1.4 US-G-04 - Book Without Account

*As a guest user, I want to book an appointment without creating a full account.*

**Acceptance: **Booking form accepts email/phone and requires Privacy Policy acknowledgement (FR-PAT-03). Booking is confirmed via email with a cancellation link. No password required.

### 7.1.5 US-G-05 - Usage Limit Notification

*As a guest user, I want to be notified when I reach my chatbot limit.*

**Acceptance: **After the 5-message session limit, a clear sign-up prompt is displayed. The chatbot stops responding until the user registers. On session expiry and return, the user is re-prompted to accept ToS.

### 7.1.6 US-G-06 - Suggestion Chips

*As a guest user, I want to see suggested prompt chips so I know what questions to ask.*

**Acceptance: **Chips visible in a row on the homepage below the search bar.

### 7.1.7 US-G-07 - Location Detection

*As a guest user, I want the system to detect my location for relevant results.*

**Acceptance: **The system requests browser geolocation. If denied → IP fallback. If neither resolves to the US/Canada → region-selection page. The chatbot refers to detected locations as 'near you' rather than naming the city verbatim.

### 7.1.8 US-G-08 - International Clinics

*As a guest user, I want to browse international clinics and request a consultation.*

**Acceptance: **Global Health Services page loads with clinic cards, filters (country, procedure, search), and the consultation form. Submission shows confirmation. AI-Mode search is available and uses the Sonnet-backed search engine.

## 7.2 Patient (Registered) User Stories

### 7.2.1 US-R-01 - Patient Registration

*As a patient, I want to sign up by selecting 'Patient' from the role options.*

**Acceptance: **Registration shows two role cards (Patient, Provider). 'Patient' supports email/password, Google OAuth, Apple OAuth. Email verification completes. Redirect to the main page.

### 7.2.2 US-R-02 - Chat History

*As a registered patient, I want my chat history saved across sessions, and I want to rename or pin conversations.*

**Acceptance: **Previous sessions are visible and loadable. The AI retains context. The chat sidebar supports rename and pin. Storage subject to legal sign-off per jurisdiction.

### 7.2.3 US-R-03 - Feedback Buttons

*As a registered patient, I want to rate chatbot advice as helpful or not.*

**Acceptance: **Thumbs-up / thumbs-down are shown below each response (including inline provider cards). Thumbs up → subtle 'Noted' acknowledgement. Thumbs down → feedback popup. Neither regenerates the response. Static shortcut buttons ('Recommend a provider', 'Recommend a facilitator') are always visible adjacent to the input.

### 7.2.4 US-R-04 - Book Appointment

*As a registered patient, I want to book from a provider profile.*

**Acceptance: **Enhanced + calendar: date picker, time slots, "Confirmed." Enhanced + no calendar: request form, "Pending." Free / Scraped: Call + Website only. Confirmation email sent. ToS acceptance and Privacy acknowledgement required. Booking subject to cancellation window FR-PAT-05.

### 7.2.5 US-R-05 - My Bookings

*As a registered patient, I want to see my bookings in the My Bookings tab.*

**Acceptance: **Shows all bookings: provider name (clickable), status, type, date, time, email, reason.

### 7.2.6 US-R-06 - OAuth Login

*As a registered patient, I want to log in via Google or Apple.*

**Acceptance: **OAuth buttons are visible on the login page. For patients, OAuth works immediately.

### 7.2.7 US-R-07 - Leave Review

*As a registered patient, I want to leave a review after my visit.*

**Acceptance: **Review form on the provider profile. System verifies a completed booking. Submitted to the moderation queue. Email on approval / rejection.

### 7.2.8 US-R-08 - Manage Profile

*As a registered patient, I want to manage my profile.*

**Acceptance: **Personal Info (name, DOB), Contact (email with verification change, phone). No stored location. Save Changes with confirmation.

### 7.2.9 US-R-09 - Bookmark Providers

*As a registered patient, I want to bookmark providers.*

**Acceptance: **Bookmark icon on cards/profiles. The bookmarked tab shows saved providers. Unauthenticated → sign-up redirect.

### 7.2.10 US-R-10 - Branch Selection

*As a registered patient, I want to select a branch for multi-location providers.*

**Acceptance: **Branch Picker modal with cards per location. Branch selection opens a profile with branch-specific data.

### 7.2.11 US-R-11 - Delete Account

*As a registered patient, I want to delete my account.*

**Acceptance: **'Delete Account' on profile page. Confirmation email. Personal data removed, bookmarks/chat deleted, bookings anonymised. Irreversible.

## 7.3 Provider User Stories

### 7.3.1 US-P-01 - Provider Self-Signup

*As a provider, I want to self-sign up via 'Become a Provider'.*

**Acceptance: **Form collects: name, clinic, specialty, address, email, phone, password. Goes to admin review. Not active until approved. Default: Free. Notification on approval / rejection.

### 7.3.2 US-P-02 - Provider Dashboard

*As a provider, I want to see my tier-appropriate dashboard.*

**Acceptance: **Free: Account + My Clinics. Enhanced: + Overview, Calendar, Portal. Leads tab additionally if Enhanced + pay-per-lead add-on. "Provider" badge. Log Out button.

### 7.3.3 US-P-03 - Overview Stats (Enhanced )

*As an Enhanced provider, I want to see my performance stats.*

**Acceptance: **Profile Views, AI Impressions, Click-throughs. Enhanced providers on the pay-per-lead add-on additionally see Total Leads, Visits, Calls, Bookings, monthly chart, leads table, and pricing breakdown.

### 7.3.4 US-P-04 - Leads & Billing (Enhanced + Pay-Per-Lead Add-On)

*As an Enhanced provider on the pay-per-lead add-on, I want to see billing and leads. *

**Acceptance: **Outstanding Balance with Pay Now (Stripe). Billing Summary. Full leads table: Date, Lead Type, User, Status, Amount.

### 7.3.5 US-P-05 - Calendar Management (Enhanced )

*As an Enhanced provider, I want to manage my calendar.*

**Acceptance: **Calendar tab shows events. Confirm / decline appointments. Google / Microsoft Calendar syncs available slots.

### 7.3.6 US-P-06 - Scheduling Config (Enhanced )

*As an Enhanced  provider, I want to configure scheduling.*

**Acceptance: **Portal tab: working days, hours, duration, booking mode.

### 7.3.7 US-P-07 - Manage Clinics

*As a provider, I want to manage my clinic locations.*

**Acceptance: **My Clinics accordion. Add/edit/remove clinics. Photo upload, 8 fields, insurance picker. Tier 2+: gallery + amenities. All edits require admin approval.

### 7.3.8 US-P-08 - Account Settings

*As a provider, I want to manage account settings.*

**Acceptance: **Account Info, Email (verification change), Password. Enhanced: Payment Method with card preview and 'Secured by Stripe'. Current tier displayed.

### 7.3.9 US-P-09 - Monthly Report (Enhanced + Pay-Per-Lead Add-On)

*As an Enhanced provider on the pay-per-lead add-on,  I want a monthly report.*

**Acceptance: **Emailed the first business day of each month with lead counts, types, total charges.

### 7.3.10 US-P-10 - Calendar Integration

*As an Enhanced provider, I want to connect my Google or Microsoft Calendar.*

**Acceptance: **Auth flow completes. Time slots appear in the booking flow. If not connected → request form.

### 7.3.11 US-P-11 - OAuth Login

*As a provider, I want to log in via Google or Apple.*

**Acceptance: **After admin approval + OAuth connection via Account tab → OAuth login works. Not available before approval/connection.

### 7.3.12 US-P-12 - Scraped Profile Actions

*As a scraped provider, I want to suggest edits, request removal, or claim my profile.*

**Acceptance: **'Suggest an Edit' and 'Request Removal' buttons on scraped profiles → admin review. 'Claim This Profile' → register → match → admin verify → linked to a Free account. Disclaimer: 'Profile data sourced from public records.'

### 7.3.13 US-P-13 - Doctor Card Management

*As a clinic provider, I want to create and manage doctor cards.*

**Acceptance: **Doctor card form on dashboard. Card appears on clinic profile. Calendar connection per card available. Removing a card removes it from all user-facing pages.

## 7.4 Facilitator User Stories

### 7.4.1 US-F-01 - Facilitator Onboarding

*As a facilitator, I want to receive a registration link from admin.*

**Acceptance: **Facilitator registers via admin-provided link. Logs in via a separate portal. Account active upon admin creation / approval.

### 7.4.2 US-F-02 - Facilitator Dashboard

*As a facilitator, I want to see my dashboard.*

**Acceptance: **Navigation: Overview, Leads, Analytics, Account. 'Facilitator' badge. Log Out button.

### 7.4.3 US-F-03 - Lead Overview

*As a facilitator, I want a quick lead summary.*

**Acceptance: **Stat cards: Total Leads, New, Converted, Conversion Rate. Recent-leads table. Click → Leads tab.

### 7.4.4 US-F-04 - Manage Leads

*As a facilitator, I want to manage my leads.*

**Acceptance: **Sortable table (Date, Name, Procedure, Country, Status, Location). Filters. Detail panel. Status: New → Contacted → Converted → Closed.

### 7.4.5 US-F-05 - Analytics

*As a facilitator, I want to see my performance analytics.*

**Acceptance: **Monthly conversion chart, status breakdown, top destinations, top procedures.

### 7.4.6 US-F-06 - Account Settings

*As a facilitator, I want to manage my account.*

**Acceptance: **Account Info, Email (verification change), Password. No Payment Method.

### 7.4.7 US-F-07 - OAuth Login

*As a facilitator, I want to log in via Google or Apple.*

**Acceptance: **After approval + OAuth connection via Account tab → OAuth login works.

## 7.5 Admin (Super Admin) User Stories

### 7.5.1 US-SA-01 - Lead Pricing

*As a Super Admin, I want to configure lead pricing per Tier 3 provider.*

**Acceptance: **Pricing fields editable per provider per lead type. Changes reflected in the next billing cycle.

### 7.5.2 US-SA-02 - Provider Tier Management

*As a Super Admin, I want to change provider tier (1 ↔ 2 ↔ 3).*

**Acceptance: **Tier field editable per provider. Change immediately affects billing, dashboard access, badge, search priority.

### 7.5.3 US-SA-03 - Provider Account Management

*As a Super Admin, I want to create / deactivate provider accounts.*

**Acceptance: **Create and deactivate actions available. Deactivated providers lose portal access and priority listing.

### 7.5.4 US-SA-04 - Approve Provider Applications

*As a Super Admin, I want to approve or reject provider signups.*

**Acceptance: **Pending applications visible. Approve / reject trigger email notifications.

### 7.5.5 US-SA-05 - Facilitator Account Management

*As a Super Admin, I want to create / deactivate facilitator accounts and generate registration links.*

**Acceptance: **Create, deactivate, generate-link actions available. Deactivated facilitators lose dashboard access and stop receiving leads.

### 7.5.6 US-SA-06 - Lead Analytics & Export

*As a Super Admin, I want to view and export lead analytics.*

**Acceptance: **Total leads, breakdown by type. Filterable by location, specialty, period, provider. CSV export functional.

### 7.5.7 US-SA-07 - Assign Consultation Leads

*As a Super Admin, I want to assign consultation forms to facilitators.*

**Acceptance: **Unassigned leads visible. Assign by procedure / region. Assigned leads appear in the facilitator dashboard. Reassignment supported.

### 7.5.8 US-SA-08 - Approve Profile Edits

*As a Super Admin, I want to review provider profile edits and clinic changes.*

**Acceptance: **Pending edits visible. Approve publishes. Reject reverts. Provider emailed either way.

### 7.5.9 US-SA-09 - Moderate Reviews

*As a Super Admin, I want to moderate user-submitted reviews.*

**Acceptance: **Pending reviews visible with text, reviewer, provider. Approve / reject. Providers can flag published reviews. Reviewer emailed on decision.

### 7.5.10 US-SA-10 - AI User Summaries

| **[POST-MVP]** Admin viewing AI-generated user summaries deferred pending legal sign-off on whether behavioural summaries constitute PHI. |
| --- |

## 7.6 Admin (Manager) User Stories

### 7.6.1 US-M-01 - Manager Access

*As a Manager, I want the same access as Super Admin except financial settings.*

**Acceptance: **All admin features accessible except lead pricing and invoice amounts. Financial settings show 'access denied'.

### 7.6.2 US-M-02 - Approve Applications & Edits

*As a Manager, I want to approve provider / facilitator edits and signups.*

**Acceptance: **Pending edits and applications visible. Approve / reject actions available.

### 7.6.3 US-M-03 - Manage Facilitator Leads

*As a Manager, I want to manage facilitator leads.*

**Acceptance: **Facilitator lead data visible with the same filters available to facilitators.

# 8. Data Requirements

## 8.1 Data Collected per User Type

### 8.1.1 Patient (Guest)

IP address, browser geolocation (if granted), derived location, selected region, session token, chatbot conversation (session-only, not persisted), booking details (name, email, phone, date, reason), token usage count.

### 8.1.2 Patient (Registered)

Email, password (hashed), role, first name, last name, DOB, phone, chatbot history (cross-session, encrypted per FR-CHAT-11), booking history, reviews submitted, bookmarked provider IDs, saved conversation titles and pin state. Location is NOT stored - it is determined per session.

### 8.1.3 Provider (Tier 1 / 2 / 3)

Name, clinic name(s), address(es) per branch, specialty, services, hours, phone, email, website per branch, uploaded photos, aggregated rating, review data, accepted insurance per clinic, calendar integration tokens (Enhanced), account-holder details, subscription tier, subscription status, renewal date. Enhanced: gallery media. Enhanced with pay-per-lead add-on: lead history, billing information (stored via Stripe).

### 8.1.4 Provider (Scraped)

Name, address, specialty, services, hours, contact info, aggregated rating, review data. All from scraping. No account credentials, no dashboard data, no billing.

### 8.1.5 Facilitator

Organisation name, contact-person name, email, phone, registration comments, lead history, lead status updates, account-approval status, account-holder details.

### 8.1.6 Admin

Name, email, role (Super Admin or Manager), action audit log.

## 8.2 Health Data Isolation

Health-related data (chatbot conversations, symptom descriptions, triage outcomes) is stored in isolated data stores, separate from general profile data, encrypted at rest and in transit, on region-appropriate AWS servers. Access is restricted to the generating user (via RBAC) and to the information custodian for audit purposes. Admin access to summaries is deferred post-MVP. Facilitators NEVER have access to chatbot data - they receive only consultation-form submissions.

## 8.3 Data Retention Policy

- Registered patient data: retained for the account duration + TBD period after deletion.
- Guest session data: handling after session TBD pending legal. Guest chat content is not persisted by default.
- Provider data: retained for the contract / subscription duration + legally required period.
- Scraped provider data: refreshed per FR-DATA-06. Stale → 'Unverified' after 1 cycle, hidden after 2.
- Facilitator data: retained for the partnership duration + legally required period.
- Lead and billing records: retained per tax and business-record requirements.
- Chat history: retained for account duration (subject to legal sign-off) with explicit opt-in consent.
- Booking records: retained independently of account status for billing / audit.

| **[TBD]** Guest data handling after session and exact retention periods post-deletion pending legal. |
| --- |

## 8.4 Access Control Matrix

- **Guest: **Chatbot (token-limited, 5 messages/session), directory (read / filter / map), profiles (read), international clinics (read / filter), consultation form (submit), booking (email / phone verification + Privacy acknowledgement). No dashboards.
- **Patient: **All guest features + full chatbot + booking + profile management + bookmarks + reviews + chat history pin/rename.
- **Free Provider:** Account tab + My Clinics tab (basic fields only). Own profile edit (admin review). No booking, calendar, analytics.
- **Enhanced Provider:** Free + Overview (analytics), Calendar, Portal, My Clinics (full: gallery + amenities). Own billing (subscription via Stripe). If on pay-per-lead add-on: + Leads tab (own lead data, invoices, payment).
- **Facilitator: **Overview, Leads, Analytics, Account. Own leads only. No provider data, no patient chatbot data.
- **Manager: **All admin features except financial settings.
- **Super Admin: **Full access including financial config, tier management, lead pricing, invoice management.

## 8.5 Data Shared with Third Parties

- **Facilitators: **Consultation-form data only (name, email, phone, contact method, procedure, country/region, gender, DOB, message). No chatbot data.
- **Anthropic: **Message content for model inference. Governed by BAA. Data is not used for model training.
- **Twilio: **Enhanced provider phone numbers (those on the pay-per-lead add-on), tracking numbers, call metadata.
- **Stripe: **Provider billing info (card, billing address). Hospital.com stores only: brand, last 4, cardholder name, expiry.
- **Google / Microsoft Calendar: **Booking event details (date, time, patient name). Calendar tokens stored for sync.
- **Google Maps API: **Map rendering with coordinates. No patient data sent.

## 8.6 Open Data Edge Cases

- Provider calendar token expiry during an active booking session - behaviour undefined.
- Scraping cycle returns data conflicting with a manually edited Enhanced profile  - recommendation: manual edits always override scraped data for registered providers.
- User IP changes mid-session (VPN switch) - do regional filters update, or remain locked to original detection?

# 9. Legal and Compliance

All data is hosted on AWS (Canada for CA users, USA for US users). Both regions are HIPAA-eligible and support BAAs. The compliance programme is grounded in the principle that HIPAA and PHIPA are security / governance standards rather than geographic constraints: the platform achieves compliance through a combination of technical safeguards (encryption, access controls, audit logging, incident response), contractual safeguards (BAAs with every third-party processor that touches health data), and organisational safeguards (designated privacy officers, documented breach response). Per-state or per-province infrastructure separation is not required.

## 9.1 Resolved Items

### 9.1.1 Data Storage Location

| **[RESOLVED]** AWS Canada for CA users, AWS USA for US users. There is no absolute restriction on storing health data outside Canada in this business model; the two-region split addresses residency proactively. Per-jurisdiction servers are explicitly NOT required. |
| --- |

### 9.1.2 Scraped Provider Profile Claims

| **[RESOLVED]** The platform is legally required to give providers the ability to edit or remove their profiles. This is implemented via the Suggest Edit + Request Removal + Claim flow (FR-PROV-18). |
| --- |

### 9.1.3 Scraped Data - Verbatim Rules

| **[RESOLVED]** Descriptions must be AI-reworded. Star ratings and review counts verbatim are acceptable. Individual reviews - only summaries, never verbatim. |
| --- |

### 9.1.4 Admin Access to User Queries

| **[RESOLVED]** Permissible but increases compliance obligations. Deferred to post-MVP; not relevant for MVP scope. |
| --- |

### 9.1.5 AI Behavioural Summaries

| **[RESOLVED]** Whether behavioural summaries constitute PHI requires analysis. Deferred post-MVP. |
| --- |

### 9.1.6 Guest Chatbot Access

| **[RESOLVED]** Guest users may interact with the chatbot after accepting ToS, subject to a message cap (default 5). Because a guest is not individually identifiable, guest ToS acceptance cannot prove consent in a dispute; access is time-limited and the user is prompted to register for continued use. |
| --- |

### 9.1.7 Medication References

| **[RESOLVED]** Mentioning medication categories and active ingredients in a general educational context is permitted with an appropriate disclaimer. The prohibited category is taking / avoiding / switching / dosing / contraindication guidance tailored to a specific user - this falls under controlled acts per RHPA s. 27(2) and is enforced via the guardrails in FR-CHAT-00 and FR-CHAT-06a. |
| --- |

### 9.1.8 Dedicated Infrastructure per Jurisdiction

| **[RESOLVED]** A dedicated server per state or province is NOT a compliance requirement and was never a legal obligation. The two-region AWS split (US + CA) plus the technical and contractual safeguards described above is sufficient. |
| --- |

## 9.2 Must Resolve Before MVP

### 9.2.1 HIPAA Gap Analysis

| **[TBD]** Full HIPAA gap analysis needed. Hospital.com does not provide treatment - only general information and referrals. If chatbot conversations (symptom descriptions) are stored, they may constitute PHI. AWS USA is HIPAA-eligible. Key action: confirm whether conversations = PHI. If yes → BAAs with Anthropic + AWS mandatory. If no → standard data protection. |
| --- |

### 9.2.2 PHIPA Gap Analysis (Ontario)

| **[TBD]** Ontario is the first launch jurisdiction. PHIPA compliance centres on: (a) lawful authority to collect / use / retain PHI (via Privacy Policy); (b) minimisation of retention to what is reasonably necessary; (c) defined retention periods and purposes; (d) contractual safeguards with third-party processors; (e) meaningful consent and clear disclosures built into the platform; (f) technical, contractual, and organisational safeguards (encryption, access controls, logging, auditability, incident response). Designate privacy officers before Ontario launch. Since data stays in AWS Canada for CA users, cross-border transfer is NOT an issue. |
| --- |

### 9.2.3 AI Disclaimer Wording

| **[TBD]** Disclaimer text (both the persistent UI disclaimer and in-line response disclaimers) must be drafted and submitted for legal approval. Implementation is defined in FR-CHAT-04; wording is not finalised. |
| --- |

### 9.2.4 BAAs with Third-Party Vendors

| **[TBD]** Priority BAAs: Anthropic (supports BAA) and AWS (supports BAA) - both mandatory. Stripe, Twilio, Google / Microsoft Calendar likely do not process health data directly and may not require BAAs. Status: in progress. Each BAA must explicitly restrict the processor from using content for any purpose outside providing the service. |
| --- |

### 9.2.5 Scraping ToS Compliance

| **[TBD]** Must review ToS for each source (Yelp, Google, RateMDs, ZocDoc, Healthgrades, Bookimed) for: scraping prohibitions, re-display limits, attribution, commercial use, API requirements. PREREQUISITE GATING ITEM. |
| --- |

### 9.2.6 Data Retention Periods

| **[TBD]** Exact retention periods are undefined for: patient data after deletion, guest session data, chat history. Must be defined before launch to match the Privacy Policy. |
| --- |

### 9.2.7 Booking Form Privacy Acknowledgement

| **[TBD]** Final wording of the inline Privacy Policy acknowledgement on the booking form (FR-PAT-03) requires legal approval. The acknowledgement itself is a confirmed product requirement - a single-checkbox click-to-agree before submission, applicable to both guest and registered bookings. |
| --- |

### 9.2.8 Controlled Acts Mapping

| **[TBD]** Compile the full list of controlled acts (RHPA s. 27(2)) and associated college by-law restrictions, then cross-reference against current chatbot guardrails (FR-CHAT-00) to identify any gaps. This is an iterative exercise planned across the engagement - not a single delivery. |
| --- |

## 9.3 Should Resolve Before MVP (Lower Risk)

### 9.3.1 HIPAA-Compliant Email Inboxes

| **[TBD]** If emails contain health data (reason for visit), the email provider may need HIPAA compliance. If emails are administrative only → standard email sufficient. Recommendation: use transactional email (SendGrid, AWS SES) with minimal health data in the message body. |
| --- |

### 9.3.2 Data Breach Notification

| **[TBD]** HIPAA: notify within 60 days. PHIPA: 'at first reasonable opportunity'. Recommendation: implement procedures matching the stricter PHIPA timing. Operational, not technical - develop a breach response plan before launch. |
| --- |

### 9.3.3 Facilitator Licensing

| **[TBD]** Medical tourism facilitators may need travel-agent licensing in some US states. Ontario does not regulate specifically. LOW RISK - facilitators are backend-only. Recommend: disclaimer that Hospital.com does not verify facilitator credentials. |
| --- |

### 9.3.4 Honeypot / Fake Profile Liability

| **[TBD]** Low risk if platform: shows disclaimer ('data from public records'), provides correction / removal mechanism (FR-PROV-18), refreshes data on schedule. |
| --- |

## 9.4 Post-MVP Legal Items

### 9.4.1 Quebec / Bill 96

| **[POST-MVP]** Quebec excluded from MVP. French-language analysis needed only for Quebec expansion. |
| --- |

### 9.4.2 State-Level Medical Disclaimers

| **[POST-MVP]** Jurisdiction-by-jurisdiction assessment after AI flows are finalised. Incremental as the platform expands. |
| --- |

### 9.4.3 Guest Chat History Transfer

| **[POST-MVP]** Whether guest health data can be attached to a registered account is deferred pending legal confirmation. |
| --- |

### 9.4.4 PIPEDA User Deletion Specifics

| **[TBD]** Access / correction / deletion processes must be operationalised. Partially addressed by FR-PAT-08 but retention periods undefined. |
| --- |

# Appendix A - Change Log

### Version 2.4 (June 2026)

- [ ] Booking cancellation window introduced: new FR-PAT-05 through FR-PAT-09. Existing FR-PAT-05 through FR-PAT-09 renumbered to FR-PAT-10 through FR-PAT-14. Default window 24 hours, configurable globally by Super Admin. Single global value for MVP.
- [ ] Tier model simplified for MVP: Tier 1 / Tier 2 / Tier 3 replaced with **Free** and **Enhanced**. Growth Partner / Custom tier deferred to post-MVP. Per-lead billing reframed as an optional opt-in add-on available to Enhanced providers, replacing the previous Tier-3-only scope. Enhanced pricing fixed: $99/yr launch promo, $299/yr list. Approved Provider badge granted automatically to Enhanced providers. Affected throughout: 1.2, 1.3, 2.2, 2.3, FR-CHAT-07, FR-CHAT-09, FR-DIR-03/08/09/20, FR-PROF-03/10, FR-PROV-01a/05/07/08/09/10/11/12/13/18/19, FR-LEAD-01/02/03/05/06/07/09, FR-ADMIN-05, FR-DATA-08b, FR-NOTIF-04/05, §4, §5.3/5.4/5.5, §7, §8.1.3, access matrix

### Version 2.2 (May 2026)

- v2.2 — Booking flow updated to support multi-branch providers: branch selection happens before booking form; calendars and availability are scoped per branch (FR-PROF-10, FR-PAT-01, FR-PAT-03, FR-PROV-09, FR-PROV-15).
- v2.2 — Branch logic update: branch selection happens before booking form; calendars and availability are scoped per branch (FR-PROF-10, FR-PAT-01, FR-PAT-03, FR-PROV-09, FR-PROV-15). FR-PROF-04 Highlights redefined as AI-generated provider summary (no stat cards). Clinic-as-entity registration added to backlog as FR-PROV-24 (nice-to-have, post-MVP); MVP scope clarified as individual-provider-only registration. §3.5 nested numbering of FR-AUTH-08/09/10 corrected. FR-CHAT-14 session expiry re-prompt flagged TBD pending client confirmation. FR-GEO-01 IP-fallback contract specified. FR-LEAD-05 Twilio tracking confirmed per-branch. FR-PROV-10 updated to reflect per-branch calendar management.

### Version 2.1 (April 2026)

- AI chatbot model updated: primary health assistant uses Claude Sonnet; provider/clinic AI search surfaces (Medical Tourism AI-Mode, Find Local Care AI-Mode, specialty-page AI search) use Claude Sonnet.
- New §3.1.0 FR-CHAT-00 - core behavioural guardrails (eight rules, aligned to RHPA s. 27(2) controlled acts).
- FR-CHAT-03 triage logic redesigned from a message-count rule to a four-scenario intent-based model (symptom-based / informational high-intent / informational low-intent / emergency).
- FR-CHAT-04 - emoji in chatbot output is now prohibited. Visual emphasis uses bold / highlight styling only.
- FR-CHAT-06a - medication references: class / chemical / general education permitted with disclaimer; user-tailored taking / stopping / dosing guidance prohibited as a controlled act.
- FR-CHAT-09 - provider cards are now rendered inside the same message-block as the text response.
- FR-CHAT-13 - static shortcut buttons (no icons) adjacent to chat input; feedback buttons under each full response; dynamic context-dependent shortcuts explicitly out of MVP scope.
- FR-CHAT-14 - guest message limit reduced from 10 to 5; ToS re-acceptance required on session expiry.
- New FR-CHAT-15 - chatbot can answer platform / FAQ questions sourced from platform content.
- New FR-CHAT-11 / §8.2 clarifications - information custodian designation; processor restrictions via BAAs; access controls, logging, auditability, incident response as mandatory.
- FR-DIR-19 - specialty subpages extended: ~77 specialty pages + procedure pages + specialty-city combo pages + HTML sitemap + AI-Mode search per subpage.
- FR-PAT-03 - booking form now requires an inline Privacy Policy acknowledgement checkbox for both guest and registered bookings.
- FR-PROV-18 - added 'Report Inaccurate Listing' button for any visitor, queuing the profile for priority re-scraping.
- FR-DATA-06 - scraping cadence split into two tracks: hard data (annual, with traffic-based prioritisation) and reviews (monthly).
- FR-DATA-08 - photo scraping restricted to Google Business Profiles only.
- §2.2.3 - Tier 1 phone/website visibility reframed as an intentional lead-magnet design, not an open question.
- §2.4 / §3.11.6 / §4.4 / §6 - removed any implication that per-state or per-province dedicated infrastructure is required.
- §9 - major restructure reflecting PHIPA as a security/governance standard rather than a geographic one; added resolved items 9.1.6 through 9.1.8; added 9.2.7 and 9.2.8.

