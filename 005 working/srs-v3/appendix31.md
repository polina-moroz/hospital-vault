# Appendix A - Change Log

### Version 3.1 (December 2026)

Section 3 rebuilt on the MVP feature list: one subsection per feature with the same number; MVP, Phase 2 and TBD marked per feature and per requirement. Acceptance criteria and user stories moved to the detailed requirement set. Open issues collected in section 9.

### Version 3.0 (December 2026)

Sections 1 to 3 rebuilt from the agreed MVP requirements; sections 4 to 9 rewritten to the MVP scope.

### Version 2.4 (June 2026)

- [ ] Booking cancellation window introduced: new FR-PAT-05 through FR-PAT-09. Existing FR-PAT-05 through FR-PAT-09 renumbered to FR-PAT-10 through FR-PAT-14. Default window 24 hours, configurable globally by Super Admin. Single global value for MVP.
- [ ] Tier model simplified for MVP: Tier 1 / Tier 2 / Tier 3 replaced with **Free** and **Enhanced**. Growth Partner / Custom tier deferred to post-MVP. Per-lead billing reframed as an optional opt-in add-on available to Enhanced providers, replacing the previous Tier-3-only scope. Enhanced pricing fixed: $99/yr launch promo, $299/yr list. Approved Provider badge granted automatically to Enhanced providers. Affected throughout: 1.2, 1.3, 2.2, 2.3, FR-CHAT-07, FR-CHAT-09, FR-DIR-03/08/09/20, FR-PROF-03/10, FR-PROV-01a/05/07/08/09/10/11/12/13/18/19, FR-LEAD-01/02/03/05/06/07/09, FR-ADMIN-05, FR-DATA-08b, FR-NOTIF-04/05, §4, §5.3/5.4/5.5, §7, §8.1.3, access matrix

### Version 2.2 (May 2026)

- v2.2: Booking flow updated to support multi-branch providers: branch selection happens before booking form; calendars and availability are scoped per branch (FR-PROF-10, FR-PAT-01, FR-PAT-03, FR-PROV-09, FR-PROV-15).
- v2.2: Branch logic update: branch selection happens before booking form; calendars and availability are scoped per branch (FR-PROF-10, FR-PAT-01, FR-PAT-03, FR-PROV-09, FR-PROV-15). FR-PROF-04 Highlights redefined as AI-generated provider summary (no stat cards). Clinic-as-entity registration added to backlog as FR-PROV-24 (nice-to-have, post-MVP); MVP scope clarified as individual-provider-only registration. §3.5 nested numbering of FR-AUTH-08/09/10 corrected. FR-CHAT-14 session expiry re-prompt flagged TBD pending client confirmation. FR-GEO-01 IP-fallback contract specified. FR-LEAD-05 Twilio tracking confirmed per-branch. FR-PROV-10 updated to reflect per-branch calendar management.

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

