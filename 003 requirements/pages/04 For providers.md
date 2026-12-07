# 04 For providers

**WBS:** HSP0130 For providers: new design & features · HSP0196 Sigma fixes (for providers) · HSP0131 For providers: QA check of existing logic · HSP0213 Leads, billing and subscriptions
**Design:** [Figma desktop](https://www.figma.com/design/1A2MbjPP6tOMQTbjfkHC37/HLTHNC_upd-13-oct?node-id=40000624-12681) · [Figma 1024 / 390](https://www.figma.com/design/1A2MbjPP6tOMQTbjfkHC37/HLTHNC_upd-13-oct?node-id=40001298-98531)
**Page:** `/en/become-provider`

## Summary

The landing for doctors and clinics: what Hospital.com gives them, the plans, sign-up and claiming an existing profile.

## Scope

In scope: the landing in the new design, the plans and card payment, sign-up and claim.

Not in scope: the provider cabinet (keeps its current function, takes the new styles), a new claim and subscription model.

## Definitions

- **Claim:** a provider takes over an existing profile on the site.
- **Plans:** Free, Enhanced, Growth Partner.

---

## PROV-LAND. Landing

**User story:** As a doctor or clinic, I want to understand what Hospital.com gives me, so that I decide to sign up or claim my profile.

**Rules**
- PROV-LAND-01. The hero has a strip of logos that scrolls endlessly (not a slider).
- PROV-LAND-02. The hero button scrolls the page to the block "A Clear Place to Start".
- PROV-LAND-03. The page has the blocks: 3 steps "Bring your practice online", doctor testimonials, FAQ, cabinet preview "Your practice, at a glance", "Built for healthcare professionals".
- PROV-LAND-04. Sign-up buttons open `/sign-up?role=provider`.
- PROV-LAND-05. Claim buttons open the search for the provider's own profile.

**Acceptance criteria**
- [ ] Given the page at 1280, 1024 and 390 px, when it opens, then every block of the design is present.
- [ ] Clicking the hero button scrolls to "A Clear Place to Start".
- [ ] Clicking a sign-up button opens `/sign-up?role=provider`.
- [ ] Clicking a claim button opens the profile search.

## PROV-PLAN. Plans

**User story:** As a provider, I want to choose a plan and pay by card, so that I get more patients and visibility.

**Rules**
- PROV-PLAN-01. Free, $0: claim, limited profile editing, 1 doctor profile.
- PROV-PLAN-02. Enhanced: $299 per year list price, $99 per year launch price. The subscription renews at the list price; the plans block says "Renews at $299/year". The provider can cancel at any time. Includes: plan badge, leads, priority in AI results, pay-per-lead as an option, photos and video, up to 10 doctor profiles, booking form, analytics.
- PROV-PLAN-03. Growth Partner, custom price: the "Schedule a call" button opens the client's call-booking page.
- PROV-PLAN-04. Enhanced is paid by card through Stripe. After payment the provider's plan changes to Enhanced and the provider gets a confirmation email.
- PROV-PLAN-05. A Super Admin changes the list price and the launch price; the plans block shows the new prices without a release.

**Acceptance criteria**
- [ ] The plans block shows Free, Enhanced and Growth Partner with the prices and items in PROV-PLAN-01 to 03.
- [ ] Given a provider on Free, when they pay for Enhanced by card, then their plan shows Enhanced and a confirmation email arrives.
- [ ] Given a Super Admin changes the launch price, when the providers page opens, then the plans block shows the new price.
- [ ] Given a failed card payment, when the provider returns to the site, then their plan stays Free.
- [ ] Given the call-booking address is set, when the provider clicks "Schedule a call", then the client's call-booking page opens.

## PROV-CLM. Sign-up and claim

**User story:** As a provider, I want to sign up or claim my existing profile and have it verified, so that I control my profile and can receive patients.

**Rules**
- PROV-CLM-01. Provider sign-up creates an application for admin review. The provider sees "Submit your details for admin review".
- PROV-CLM-02. A profile is claimed by a code sent by SMS or by an email address on the clinic's domain.
- PROV-CLM-03. At sign-up, an existing profile with the same phone or email is looked up. When one is found, the provider sees it with the question "Is this your profile?" and confirms or declines it. Nothing is linked without the provider's confirmation.
- PROV-CLM-04. A claimed profile cannot be claimed again, including after a data import.
- PROV-CLM-05. A data import does not overwrite the provider's own edits.
- PROV-CLM-06. An approved application starts on the Free plan.

**Acceptance criteria**
- [ ] Given a provider signs up, when they submit, then they see "Submit your details for admin review" and the application appears for the admin.
- [ ] Given an admin approves the application, when the provider signs in, then their plan is Free.
- [ ] Given an existing profile with the same phone, when the provider signs up, then they see that profile with "Is this your profile?".
- [ ] Given a correct SMS code, when the provider enters it, then the profile becomes theirs.
- [ ] Given an email on the clinic's domain, when the provider confirms it, then the profile becomes theirs.
- [ ] Given a claimed profile, when a data import runs and another person tries to claim it, then the claim is refused.
- [ ] Given a provider edited their profile, when a data import runs, then their edits stay.

---

## Open questions

- PROV-LAND: Are the doctor testimonials real? Where do the two missing ones come from?
  Until answered: the block is laid out with placeholder texts.
- PROV-LAND: Which FAQ answers go on the page?
  Until answered: the FAQ from the current site.
- PROV-LAND: Where does the button in the testimonials block lead?
  Until answered: to provider sign-up.
- PROV-LAND: Is "Join as Medical Facilitator" shown while Global Care is out of the MVP?
  Until answered: not shown.
- PROV-PLAN: Is Growth Partner part of the MVP?
  Until answered: shown as in PROV-PLAN-03.
- PROV-PLAN: The address of the client's call-booking page.
  Until answered: "Schedule a call" keeps its current target.
- PROV-PLAN: After the call, how does a provider get the Growth Partner plan?
- PROV-PLAN: Which plan items work at launch (for example analytics, pay-per-lead)? An item that does not work: removed from the list?
  Until answered: all items are listed.
- PROV-PLAN: Does a free claimed profile show a badge? What is the paid plan badge called (Approved Provider, Verified)?
  Until answered: badges as on the current site.
- PROV-PLAN: What does the provider see after a failed card payment?
- PROV-PLAN: Where does a Free provider upgrade to Enhanced, and does the plan switch at once or at the end of the period? What happens to photos, doctor profiles and bookings on downgrade?
- PROV-CLM: How does a provider prove a profile is theirs: SMS code, email on the clinic's domain, or a phone / email match checked by an admin?
  Until answered: as in PROV-CLM-02.
- PROV-CLM: After sign-up, which message does the provider see: "Submit your details for admin review" or "Provider accounts require admin approval before going live."?
  Until answered: "Submit your details for admin review".
- PROV-CLM: Is the new claim and subscription model still planned?
  Until answered: not built.
- PROV-CLM: Is identity and licence verification in the MVP? What does the Verified badge mean without it?
  Until answered: not built.
