# 04 For providers

**WBS:** HSP0130 For providers: new design & features · HSP0196 Sigma fixes (for providers) · HSP0131 For providers: QA check of existing logic · HSP0213 Billing: plans & lead pricing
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

#### PROV-LAND-01
[new] · HSP0130 Frontend: For providers landing
The hero has a strip of logos that scrolls endlessly (not a slider).

#### PROV-LAND-02
[new] · HSP0130 Frontend: For providers landing
The hero button scrolls the page to the block "A Clear Place to Start".

#### PROV-LAND-03
[new] · HSP0130 Frontend: For providers landing
The page has the blocks: 3 steps "Bring your practice online", doctor testimonials, FAQ, cabinet preview "Your practice, at a glance", "Built for healthcare professionals".

#### PROV-LAND-04
[exists] · HSP0130 Frontend: For providers landing
Sign-up buttons open `/sign-up?role=provider`.

#### PROV-LAND-05
[new] · HSP0130 Frontend: For providers landing
Claim buttons open the search for the provider's own profile.

**Acceptance criteria**
- [ ] Given the page at 1280, 1024 and 390 px, when it opens, then every block of the design is present.
- [ ] Clicking the hero button scrolls to "A Clear Place to Start".
- [ ] Clicking a sign-up button opens `/sign-up?role=provider`.
- [ ] Clicking a claim button opens the profile search.

## PROV-PLAN. Plans

**User story:** As a provider, I want to choose a plan and pay by card, so that I get more patients and visibility.

#### PROV-PLAN-01
[exists] · HSP0213 BA: agree plans and lead billing
The plans block lists Free, $0: claim, limited profile editing, 1 doctor profile.

#### PROV-PLAN-02
[exists] · HSP0213 BA: agree plans and lead billing
Enhanced: $299 per year list price, $99 per year launch price. The subscription renews at the list price; the plans block says "Renews at $299/year. Cancel anytime". The provider can cancel at any time. The plans block lists: plan badge, leads, priority in AI results, pay-per-lead as an option, photos and video, up to 10 doctor profiles, booking form, analytics.

#### PROV-PLAN-03
[fix D-27] · HSP0196 Fix: «Schedule a call» leads to a placeholder
Growth Partner, custom price: the "Schedule a call" button opens the client's call-booking page.

#### PROV-PLAN-04
[change] · HSP0131 Check: Enhanced subscription payment and tier notifications
Enhanced is paid by card through Stripe. After payment the provider's plan changes to Enhanced and the provider gets a confirmation email.

#### PROV-PLAN-05
[change] · HSP0213 BA: agree plans and lead billing
A Super Admin changes the list price and the launch price; the plans block shows the new prices without a release.

**Acceptance criteria**
- [ ] The plans block shows Free, Enhanced and Growth Partner with the prices and items in PROV-PLAN-01 to 03.
- [ ] Given a provider on Free, when they pay for Enhanced by card, then their plan shows Enhanced and a confirmation email arrives.
- [ ] Given a provider already approved and on Free, when they pay for Enhanced, then a confirmation email arrives.
- [ ] Given a Super Admin changes the launch price, when the providers page opens, then the plans block shows the new price.
- [ ] Given a failed card payment, when the provider returns to the site, then their plan stays Free.
- [ ] Given the call-booking address is set, when the provider clicks "Schedule a call", then the client's call-booking page opens.

## PROV-CLM. Sign-up and claim

**User story:** As a provider, I want to sign up or claim my existing profile and have it verified, so that I control my profile and can receive patients.

#### PROV-CLM-01
[exists] · HSP0131 Check: provider self-signup, claim and application review
Provider sign-up creates an application for admin review. After submitting, the provider sees that the application is submitted and will be reviewed, and gets an email once it is approved.

#### PROV-CLM-02
[exists] · HSP0131 Check: provider self-signup, claim and application review
A profile is claimed by a code sent by SMS to the phone on the profile, or by an email address on the domain of the website on the profile.

#### PROV-CLM-03
[new] · HSP0131 Check: duplicate profile detection
At sign-up, an existing profile with the same phone or email is looked up. When one is found, the provider sees it with the question "Is this your profile?" and confirms or declines it. Nothing is linked without the provider's confirmation.

#### PROV-CLM-04
[fix B-05] · HSP0196 Fix: claimed profile can be claimed again after import
A claimed profile cannot be claimed again, including after a data import.

#### PROV-CLM-05
[fix B-05] · HSP0196 Fix: claimed profile can be claimed again after import
A data import does not overwrite the provider's own edits.

#### PROV-CLM-06
[exists] · HSP0131 Check: provider self-signup, claim and application review
An application approved without payment starts on the Free plan.

#### PROV-CLM-07
[exists] · HSP0131 Check: provider self-signup, claim and application review
A profile claimed by SMS code waits for admin approval. A profile claimed by email on the website's domain is approved at once.

#### PROV-CLM-08
[exists] · HSP0131 Check: provider self-signup, claim and application review
A profile without a phone number cannot be claimed by SMS code.

#### PROV-CLM-09
[exists] · HSP0131 Check: Enhanced subscription payment and tier notifications
During sign-up the provider may pay for Enhanced or skip the payment.

**Acceptance criteria**
- [ ] Given a provider signs up, when they submit, then they see that the application is submitted for review and the application appears for the admin.
- [ ] Given an admin approves an application without payment, when the provider signs in, then their plan is Free.
- [ ] Given a provider at the payment step of sign-up, when they skip it, then the application is submitted without payment.
- [ ] Given an existing profile with the same phone, when the provider signs up, then they see that profile with "Is this your profile?".
- [ ] Given the provider declines "Is this your profile?", when sign-up completes, then the existing profile is not linked to them.
- [ ] Given a correct SMS code, when the provider enters it, then the profile becomes theirs and waits for admin approval.
- [ ] Given an email on the domain of the profile's website, when the provider confirms it, then the profile becomes theirs and is approved.
- [ ] Given a profile without a phone number, when the provider picks the SMS claim, then the claim is refused.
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
- PROV-PLAN: After the call, how does a provider get the Growth Partner plan?
  Until answered: an admin sets the plan by hand.
- PROV-PLAN: Which plan items work at launch (for example analytics, pay-per-lead)? An item that does not work: removed from the list?
  Until answered: all items are listed.
- PROV-PLAN: Are the doctor profile limits (1 on Free, up to 10 on Enhanced) enforced, or plan text only?
  Until answered: plan text only.
- PROV-PLAN: Does a free claimed profile show a badge? What is the paid plan badge called (Approved Provider, Verified)?
  Until answered: badges as in SR-CARD-11.
- PROV-PLAN: What does the provider see after a failed card payment?
- PROV-PLAN: Where does a Free provider upgrade to Enhanced, and does the plan switch at once or at the end of the period? What happens to photos, doctor profiles and bookings on downgrade?
- PROV-CLM: How does a provider prove a profile is theirs: SMS code, email on the clinic's domain, or a phone / email match checked by an admin?
  Until answered: as in PROV-CLM-02.
- PROV-CLM: What exact text does the provider see after sign-up?
  Until answered: the text of the current site.
- PROV-CLM: Does the Enhanced payment step stay in sign-up?
  Until answered: as in PROV-CLM-09.
- PROV-CLM: Is the new claim and subscription model still planned?
  Until answered: not built.
- PROV-CLM: Is identity and licence verification in the MVP? What does the Verified badge mean without it?
  Until answered: not built.

**To confirm with the client**
- PROV-PLAN-05: a Super Admin changes the prices, and the plans block shows them without a release.
- PROV-CLM-03: duplicate lookup by phone and email at sign-up with "Is this your profile?".
- PROV-CLM-07: an SMS claim waits for admin approval, an email claim is approved at once.
