# 2026-12-21 Team WBS update

Recording: [Fathom](https://fathom.video/calls/943788006)

Internal call, no client. Roles: PM, BA, tech lead (AI chat, security), backend, frontend, data, QA.

## Action items

| Who | What | When |
|---|---|---|
| Tech lead | Merge own frontend PRs (chat security, captcha for guests); then dev goes to stage in full | today |
| Tech lead | Raise the Terms re-ask period in the chat from 5 to about 15 minutes | today |
| Tech lead | Check the guest limit is 5 messages; check the client's last Slack message on the daily spend cap | today |
| Tech lead | Finish the DevOps security report, re-run the scanner, so the security part can go to the client | aim: 22.12 |
| Frontend | Review the 6 chat bugs raised by the tech lead, say which are fixed and ready for testing | today |
| Frontend | Merge the backend's insurance PRs (22); finish clinic registration | today |
| QA | Test the chat on dev: new design, guest Terms, 5 guest messages, daily spend cap in admin (set 1 USD, use the chat as a guest until it stops, raise it back) | today, first |
| QA | Re-check own chat bugs (personal data warning, "where am I", "why use this instead of Google"): state what is expected or close | today |
| QA | After the chat: go through about 30 security tasks in Ready for testing, close those that are technical and cannot be tested, return the list | after chat |
| Backend | Stripe: check the stage account can take payments (has access now) | today |
| Backend | Map bug on the results page | today |
| Backend | Search: related specialties return the same results (dental, dentist, pediatric dentist and the rest of the 5) | today, after data |
| Data | Location list: keep only Texas and Ontario cities, clean them, remove duplicates (two Austins) | open |
| BA | Think how location search should look later (other sites use Google Maps, paid) | later |
| BA | Check the feature list covers clinic branches (one clinic, several addresses) | open |
| BA + PM | Separate call: what to ask the client, only gaps that block work | today |
| PM | Tell the client: chat goes to them on 22.12 morning; booking in the chat is not ready | 22.12 |

## Decisions and facts

**Chat**
- The chat goes to the client on 22.12 in the morning, not today. Goal: early client feedback.
- A guest who does not accept the Terms cannot use the chat. Task HD-1397 is not about that: chat history consent concerns signed-in patients.
- Stage chat does not work: stage has an old frontend. Testing is on dev; stage is the release candidate and gets the full dev after QA gives the green light.
- Guests: 5 free messages (client confirmed), probably already so. Daily spend cap for guests is in admin and can be changed any time.
- Blocking data-centre traffic: later; the client is told it is being considered.
- Booking from the chat does not work yet; it goes with the booking epic. Unclaimed providers will also need booking.

**Security**
- All security work is on the tech lead; nothing on the data engineer. The vault keys task is obsolete.
- Part of the security tasks cannot be checked by QA (logs, backend internals): QA closes them as technical.

**Data and search**
- The city list has junk from US public registers (Afghanistan, an "Ontario" city in another province, duplicate Austin). Only Texas and Ontario cities stay in the list.
- Clinic branches are not built: one clinic at several addresses is still several clinics.

**Client answers (BA)**
- Client agreed on plans, dashboards, no photo gallery now, and a Verified badge set by hand in admin. Admin has no verification yet: it has to be added.
- Fewer questions to the client: ask only what blocks the team.

**Plan**
- This week: close home page, analytics, Find Care with search, SEO pages, providers, design system (about 80% done).
- Clinics start at the end of this week, not 28.12. Risk of missing 8.01.
