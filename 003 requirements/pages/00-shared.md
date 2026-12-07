# 00 Shared: header, footer, service pages

**WBS:** HSP0100 Design system & components · HSP0176 Sigma fixes (search)
**Design:** [Figma, HLTHNC_upd-13-oct](https://www.figma.com/design/1A2MbjPP6tOMQTbjfkHC37/HLTHNC_upd-13-oct)

## Summary

Elements present on every public page of the new design: the header, the footer, legal and service pages, regional availability, and the rules shared by all pages. Users: guests, patients, providers, facilitators.

## Scope

In scope: header per role, footer, Privacy and Terms pages, cookie notice, error and empty pages, regional availability, site-wide language, layout and accessibility rules.

Not in scope: notification bell, switching between a personal and a provider account, language switcher.

## Definitions

- **Guest:** a visitor who is not signed in.
- **Patient:** a signed-in user with a personal account.
- **Provider:** a signed-in doctor or clinic account.
- **Facilitator:** a signed-in medical facilitator account.

---

## SH-HDR. Header

**User story:** As a visitor, I want to reach search, the AI chat, the providers section and my account from any page, so that I never have to return to the home page to navigate.

#### SH-HDR-01
[exists] · HSP0100 Header
The menu holds three items: Find care opens `/find-local-care/providers`, Global care opens `/medical-tourism`, For providers opens `/become-provider`.

#### SH-HDR-02
[new] · HSP0100 Header
The "Search with AI" button opens the AI chat.

#### SH-HDR-03
[exists] · HSP0100 Header
A guest sees Log in and Sign up.

#### SH-HDR-04
[change] · HSP0100 Header
A patient sees an avatar. The avatar opens a menu: Saved, Appointments, Account settings, Log out.

#### SH-HDR-05
[exists] · HSP0100 Header
A provider and a facilitator see a role badge ("Provider", "Facilitator") next to the logo and Log out.

#### SH-HDR-06
[exists] · HSP0100 Header
The header has no notification bell and no account switcher.

**Acceptance criteria**
- [ ] Given a guest, when any page opens, then the header shows Log in and Sign up and no avatar.
- [ ] Given a signed-in patient, when the avatar is clicked, then the menu shows Saved, Appointments, Account settings, Log out.
- [ ] Given a signed-in patient, when Saved or Appointments is clicked, then the matching account page opens.
- [ ] Given a signed-in provider or facilitator, when any page opens, then the role badge is shown next to the logo.
- [ ] For every role, the header shows no bell and no account switcher.
- [ ] Each menu item opens the address in SH-HDR-01.

## SH-FTR. Footer

**User story:** As a visitor, I want to find site sections, legal pages and social links in the footer, so that I can reach them from any page.

#### SH-FTR-01
[change] · HSP0100 Footer with cross-links
The footer holds site sections, legal pages (Privacy Policy, Terms & Conditions) and a block for providers, laid out per the design.

**Acceptance criteria**
- [ ] Given any page, when the Privacy Policy or Terms & Conditions link is clicked, then the matching page opens.
- [ ] Each footer link opens its page; no link leads to an error page.

## SH-SRV. Legal and service pages

**User story:** As a visitor, I want clear legal pages, a cookie notice and helpful error and empty pages, so that I understand what happened and where to go next.

#### SH-SRV-01
[new] · HSP0100 Privacy / Terms pages
Privacy Policy and Terms & Conditions are separate pages reachable from the footer.

#### SH-SRV-02
[new] · HSP0100 Cookie consent banner
A visitor sees a cookie notice.

#### SH-SRV-03
[new] · HSP0100 Error pages 404 / 500 and empty states
A missing page shows a "page not found" page.

#### SH-SRV-04
[new] · HSP0100 Error pages 404 / 500 and empty states
A server failure shows an error page.

#### SH-SRV-05
[new] · HSP0100 Error pages 404 / 500 and empty states
Service pages and empty states use the new design system.

**Acceptance criteria**
- [ ] Given a first visit, when any page opens, then the cookie notice is shown.
- [ ] Given a non-existent address, when it is opened, then the "page not found" page is shown.

## SH-GEO. Regional availability

**User story:** As a visitor from a region the service does not cover, I want to see that the site is not available where I am, so that I do not try to use it.

#### SH-GEO-01
[fix D-07] · HSP0176 Fix: Quebec is not blocked
A visitor located in Quebec sees a page that explains which regions the service covers instead of the site. The check runs on every page.

#### SH-GEO-02
[fix D-07] · HSP0176 Fix: Quebec is not blocked
Providers located in Quebec do not appear in search results or chat suggestions.

**Acceptance criteria**
- [ ] Given a visitor located in Quebec, when any page opens, then the regional availability page is shown instead of the page.
- [ ] Given a search in Canada, when the results load, then no provider located in Quebec is listed.

---

## NFR

- Language: English only. No language switcher, no language field in forms.
- Layouts: desktop 1280 px and wider, tablet 768 to 1279 px, mobile 320 to 767 px. The design covers 1024 px and 390 px. Provider and admin cabinets: desktop first, readable on mobile.
- Accessibility: WCAG 2.1 AA. Every page has one H1, every meaningful image has alt text, keyboard navigation works, keyboard focus is visible, text contrast is at least 4.5:1.
- Page load: 3 seconds or less on a 10 Mbps connection.
- Search results: shown within 2 seconds for up to 500 matching providers, with any combination of filters (insurance, video visits, available today included).
- Browsers: the latest two major versions of Chrome, Firefox, Safari and Edge.

## Open questions

- SH-HDR: Is the Global care menu item shown while Global Care is out of the MVP?
  Until answered: the item stays and opens the current Global Care page.
- SH-FTR: Which links make up the footer? Are the SEO cross-links fixed or managed?
  Until answered: the footer shows sections and legal pages; the SEO link block is not shown.
- SH-FTR: Which social networks, and their links?
  Until answered: social icons are not shown.
- SH-SRV: Who supplies and approves the Privacy and Terms texts?
- SH-SRV: What choices does the cookie notice give, and when is it shown again?
- SH-SRV: What do the error and "page not found" pages offer the visitor (links, search)?
- SH-SRV: The design has no mockups for the "page not found" page, the cookie notice and empty states. When do they arrive?
  Until answered: these pages are built in the new design system without mockups.
- SH-GEO: What does the regional availability page say?
- NFR: The project has no "project standards" page for the DF development standards (security, sign-in, public pages and SEO). Which standards and levels apply?
