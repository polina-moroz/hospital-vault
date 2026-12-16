# 2026-12-16 Client UX Design

Recording: [Fathom](https://fathom.video/calls/936634226)

Client call. Roles: client (product owner side, three people), PM, BA, tech lead, frontend. Topic: Enhanced plan scope, clinic booking, AI chat cost and security. Duration: 40 min.

## Action items

| Who | What | When |
|---|---|---|
| Client | Final list of Enhanced plan perks in writing, with the wording for the site | open |
| Client | Which analytics the subscribed provider sees in the dashboard, from the metrics collected in the MVP | open |
| Client | Anonymous chat: a daily spend limit or no chat for guests; reply after an internal call | open |
| Client | Follow up with the design agency on the Figma files | tomorrow |
| BA | Requirements: online booking for clinics on Enhanced with a wished practitioner field (change request) | next |
| BA | Requirements: search impressions in analytics; provider dashboard on Enhanced | next |
| Tech lead | Anonymous chat security fixes with a daily spend limit and email alerts; test | tomorrow |

## Decisions and facts

**Enhanced plan:**
- One plan for doctors and clinics: same perks, same price, $99 for the first year, shown with a crossed-out $299.
- MVP plans: Free and Enhanced. Growth Partner is out of the MVP.
- Enhanced perks in the MVP: better visibility in search and the AI chat; online booking; a performance dashboard (profile views, clicks, search impressions and other analytics collected in the MVP).
- A claimed provider without a subscription does not see the dashboard.
- Verified badge, photos and videos, before-and-after gallery: phase 2.
- Pay-per-lead: phase 2. In the MVP leads are collected as analytics in the admin panel; the client may invoice providers manually.
- Linking doctors to a clinic is not a paid perk: any claimed clinic links doctors.

**Clinic booking (change request):**
- A clinic on Enhanced gets online booking, as a doctor does, on top of the agreed request form.
- The patient picks a slot in the clinic's schedule and, optionally, a wished practitioner from the clinic's doctors. No per-doctor calendars inside a clinic; when the practitioner is busy, the clinic handles it.
- The booking is confirmed at once and goes to the clinic's connected Google or Outlook calendar.
- Free and unclaimed clinics keep the request form.

**Analytics:**
- Search impressions are collected: a profile shown in the directory or in the AI chat results, clicked or not.

**AI chat cost and security:**
- Prompt optimisation cut a test run from $17 to $0.7; cloud billing figures confirm tomorrow. Optimisation repeats after each larger set of chat changes.
- Proposal: a daily spend limit for all anonymous chat use, set in settings, with email alerts at 50% and 75%; when reached, the guest chat stops for the day with a message. Alternative: no chat for guests. The client decides after an internal call.

**Design:**
- No new Figma from the design agency yet; expected Thursday or Friday.

## Minutes

**Enhanced plan.** BA asked what the paid plan gives doctors and clinics in the MVP. The client wants one plan for both with the same perks and price. Most perks in the client's mock-up come down to better search placement; badge, galleries and pay-per-lead go to phase 2. The provider dashboard with collected analytics became the third perk. Agreed: the client sends the final perks and wording, and the dashboard metrics.

**Clinic booking.** The client asked why clinics cannot have online booking, citing booking apps where the patient picks a service, a practitioner and a slot. BA explained the gap: a clinic has one calendar and collected doctors have none, so a chosen doctor may be busy. Agreed: clinic booking with a wished practitioner field, not tied to per-doctor calendars; the clinic resolves conflicts; a patient who does not care about the doctor leaves the field empty. The team reuses the doctor booking and the practitioner list of the request form.

**AI chat cost and security.** Tech lead reported the optimisation results and proposed a daily spend cap for anonymous use as the last line of defence against bots. Closing the chat for guests is the alternative. Security fixes go in tomorrow; the client replies on the guest chat later.

**Design.** The team waits for the agency's Figma; the client follows up.
