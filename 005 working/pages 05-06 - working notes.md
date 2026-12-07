# Pages 05-06 (doctor profile, clinic): working notes

Working notes beside [05-doctor-profile](05-doctor-profile.md) and [06-clinic](06-clinic.md). Not a requirement. Sources per rule and code evidence for each label. Code paths are relative to the stage code snapshot (`code/frontend/src`, `code/backend/web_app`).

Source keys: Figma PD-n = "Providers Details" desktop frame n; Figma PP = "Provider profiles" 1024 / 390; Figma CL = "Clinic" desktop; SRS = SRS v2.4; DS = client data spec (Hospital.com_Directory_Data_Spec.xlsx, as summarised in `005 working/mvp scope - call sources.md`); MVP = `003 requirements/mvp-scope.md`.

FE profile = `app/[locale]/(patient-pages)/find-local-care/providers/[id]/`; FE hero = `features/find-local-care/profile/HeroSection/`; FE clinic = `features/find-local-care/clinics/components/profile/`.

## 05 Doctor profile

| ID | Source | Label evidence |
|----|--------|----------------|
| DOC-PAGE-01 | Stage behaviour | FE profile `page.tsx`: `buildEntitySlug` + `permanentRedirect` when slug differs |
| DOC-PAGE-02 | Stage behaviour | FE profile `page.tsx`: `notFound()`; `_components/ProviderPageStates` `ProviderUnavailableState`; metadata "Provider Temporarily Unavailable" |
| DOC-PAGE-03 | Figma PD-1..5 breadcrumb "Home > Providers > name" | Stage breadcrumb has 4 items: Home, Find Local Care, Providers, name (`page.tsx`) -> change |
| DOC-PAGE-04 | Figma PD-1, PP 1024 and 390 order | Stage: Locations card first in main column, sidebar booking on right; different blocks -> change |
| DOC-PAGE-05 | DS "last_verified_at shown on profiles"; MVP "A profile shows the date it was last checked" | No such field on page -> new |
| DOC-PAGE-06 | WBS legacy row HD-429; Figma PP | Responsive layout exists (Tailwind breakpoints) but not the new design; label change, not verified on a device |
| DOC-PAGE-07 | Figma (blocks only with data); WBS HD-1044 | `buildProviderProfileViewModel.ts` returns null for empty lists and page skips them, but About, QuickInfo, Reviews always mounted (Reviews returns null without rating) -> change |
| DOC-HERO-01 | Figma PD-1..5 card | Stage hero: name, specialty, location, parent clinic, years, stars "from N reviews", languages, stats row; badges "Telehealth Available" / "Accepting New Patients" (`CareAvailabilityBadges.tsx`) -> change |
| DOC-HERO-02 | Figma tags; SRS FR-DATA-21 | Stage shows badges when `has_telehealth` / `is_accepting_patients` true, falls back to the primary clinic value (`buildProviderProfileViewModel.ts`) -> change |
| DOC-HERO-03 | DS claimed-only fields; MVP Data row | Stage shows languages / visit reasons / awards whenever data exists, no claimed check -> change. Whether unclaimed records carry these fields today: not verified |
| DOC-HERO-04 | Figma PD-3..5 blue check after name; WBS D-19 | Stage: "Claimed" pill with tooltip (`ProviderStatusBadges.tsx`) and check on photo when `has_badge` (backend `has_provider_badge` = approved and not scraped, `apps/user/models.py` ~l.359) -> change |
| DOC-HERO-05 | SRS FR-CHAT-09b; consistent with SR-CARD-10 | Profile hero shows no distance (`formatProviderLocation` address only) -> change |
| DOC-HERO-06 | SRS FR-PAT-11, US-R-09; FC-LAND-08 | `BookmarkButton.tsx`: logged-in toggles; guest gets toast "Sign up to save" (messages `providerCard.bookmark.signup`), no redirect -> change |
| DOC-HERO-07 | Figma PD "Book online", PP 390 sheet | Stage hero button "Book Appointment" opens modal when `canBookOnline` (`ActionCollumn.tsx`) -> change |
| DOC-HERO-08 | WBS legacy HD-990 | Not verified in code; label change is a guess (ticket says location missing on profile) |
| DOC-INFO-01 | Figma About; SRS FR-PROF-05 | `AboutSection` exists with `about_summary` -> change (design) |
| DOC-INFO-02 | Sigma B-16; SRS FR-DATA-09, FR-DATA-11; client call 11-30 "has to be paraphrase" | Fix code B-16 |
| DOC-INFO-03 | Figma PD-1 "Education & credentials" | Stage: separate EducationBackground and BoardCertifications blocks; board cert is one value (`doctor.certification`) -> change |
| DOC-INFO-04 | Figma "Practice affiliations" link | Stage hero links parent clinic to clinic profile (`HeroSection.tsx`, `clinicProfilePath`) -> exists (location of the link changes) |
| DOC-INFO-05 | Figma "Additional information" | Stage QuickInfo has gender, npi, languages among other fields -> change |
| DOC-INFO-06 | Figma chips | Stage Specialties groups conditions + visit reasons -> change |
| DOC-INFO-07 | Figma "+100 more plans" | `InsuranceSection/ItemsList.tsx`: 9 visible, "+ N more plans accepted" -> exists (text differs) |
| DOC-INFO-08 | Figma PD-2 search dropdown | `ItemsList.tsx` search filters plans -> exists |
| DOC-INFO-09 | SRS 3.x line 514 (insurance UI US-only, hidden for Canada) | No country check in `InsuranceSection.tsx` -> change |
| DOC-REV-01 | Figma; SRS FR-DIR-10, FR-DATA-10; MVP Data | `ReviewSection/ReviewsSection.tsx` shows aggregate rating, count -> exists |
| DOC-REV-02 | DS "Review summary label"; Sigma B-17 | Stage shows summary bullets under "Aggregate rating across multiple review platforms." with no AI label -> change |
| DOC-REV-03 | SRS FR-DATA-11, FR-DIR-18 | Stage shows no individual reviews -> exists |
| DOC-REV-04 | DS "report / removal link" | Not in code -> new |
| DOC-REV-05 | Stage | `ReviewsSection.tsx` returns null without rating -> exists |
| DOC-BOOK-01 | SR-CARD-04; SRS FR-PROF-10 | Backend `apps/user/services/booking_eligibility.py` + `can_accept_bookings` = enhanced and approved; schedule/working days required. Note: stage requires a schedule with working days, not strictly a synced calendar -> exists kept as in SR-CARD-04 |
| DOC-BOOK-02 | Figma PD-3 | Stage sidebar "Book an Appointment" with "View Availability" button then flow (`SidebarBooking.tsx`, `SidebarBookingFlow.tsx`) -> change |
| DOC-BOOK-03 | Figma PD-3, PD-4 | Same -> change |
| DOC-BOOK-04 | SR-CARD-03; Figma switch | No In person / Video switch on stage profile -> change |
| DOC-BOOK-05 | WBS legacy HD-1030; Figma booking "local time" | `features/patient-booking/utils/slots.ts` formats with a time zone when given; which zone is used not verified -> exists, unverified |
| DOC-BOOK-06 | Figma PD-1 "Request an appointment"; SR-CARD-05, SR-CARD-09 | Stage: no booking -> `SidebarContactCard` (phone); request-only mode uses the slot picker ("Request an Appointment") -> change |
| DOC-BOOK-07 | Figma PP 390 "Request appointment" sheet | Stage uses a modal (`BookAppointmentModal.tsx`), not the new sheet -> new |
| DOC-BOOK-08 | Figma Location card; SRS FR-PROF-07 (Get directions to Google Maps, new tab) | Stage `clinic-locations/ClinicLocationsCard.tsx` map + list; no directions link found -> change |
| DOC-BOOK-09 | WBS legacy HD-1031 | Not verified in code; same availability source assumed -> exists, unverified |
| DOC-ACT-01 | SRS FR-PROV-18; 04 PROV-CLM | `ProviderClaimButton` shown when `is_scraped` (`HeroSection.tsx`) -> exists |
| DOC-ACT-02 | SRS FR-PROV-18 | `ProviderRemovalRequestButton` when `is_scraped` (`ActionCollumn.tsx`); admin review per SRS, not traced in backend |
| DOC-ACT-03 | Stage | Both buttons only for scraped -> exists |

Removed during drafting: a double-booking rule tied to Sigma E-10 (E-10 is about confirmation overwriting a cancellation; belongs to the Booking page).

## 06 Clinic

| ID | Source | Label evidence |
|----|--------|----------------|
| CLN-PAGE-01 | Stage | `app/[locale]/(patient-pages)/find-local-care/clinics/[id]/page.tsx`: slug + `permanentRedirect` -> exists |
| CLN-PAGE-02 | Stage; WBS HD-516 | Same file: `notFound()`, `ClinicUnavailableState` "Clinic profile is temporarily unavailable", "Back to search" -> exists |
| CLN-PAGE-03 | Figma CL "Home > Clinics > name" | Stage: Home, Find Local Care, Clinics, name (`ClinicProfile.tsx`) -> change |
| CLN-PAGE-04 | Figma CL; HD-236 | Stage sidebar: booking, contact card, hours -> change |
| CLN-PAGE-05 | DS last_verified_at | Not on page -> new |
| CLN-PAGE-06 | Figma; HD-236 | Several clinic blocks always mounted -> change |
| CLN-HERO-01 | Figma CL card | Stage hero `isDoctor=false`: categories joined " · ", address, rating, stats strip, call button -> change |
| CLN-HERO-02 | Figma CL bookmark; Bookmarks "Clinics" tab; FC-LAND-07; MVP "Cut if it costs too much" | Stage hero renders bookmark only when `isDoctor` (`HeroSection.tsx`) -> new |
| CLN-INFO-01 | Figma "About the clinic" | `AboutSection` with `about_summary` -> change (heading) |
| CLN-INFO-02 | Sigma B-16; SRS FR-DATA-09 | fix |
| CLN-INFO-03 | Figma "Services & visit reasons"; DS claimed-only visit reasons; HD-1049 | Stage Specialties groups: core specialties, services, procedures, reasons to visit -> change |
| CLN-INFO-04 | Figma "Meet the care team"; SRS FR-DATA-26 | `ClinicProviders.tsx` list of providers -> change |
| CLN-INFO-05 | Figma "View profile" | `ClinicProviders.tsx` links `providerProfilePath` -> exists |
| CLN-INFO-06 | Figma "Show More" | Stage: >6 shows 5 + "View all N providers" -> change |
| CLN-INFO-07 | Figma CL insurance; SRS line 514 | Same component as doctor, no country check -> change |
| CLN-INFO-08 | Figma "Planning your visit"; DS languages claimed-only | Clinic hero passes `languages={null}`; no accessibility block -> new |
| CLN-REV-01 | DS ratings (Google Maps for clinics); HD-1019 | `ReviewsSection` with clinic aggregate -> exists |
| CLN-REV-02 | DS label + report / removal link; B-17 | change |
| CLN-REV-03 | SRS FR-DATA-11 | exists |
| CLN-REV-04 | DS "Canada: Google Places live with source label, not stored" | No source label in code -> new |
| CLN-REV-05 | Stage | `ReviewsSection` returns null -> exists |
| CLN-SIDE-01 | DS US clinics "No booking on day 1"; MVP "Clinics have no booking at launch" | Stage `ClinicBooking.tsx`: "Book an Appointment", "Choose a provider", "Book" for clinic doctors -> change (removed) |
| CLN-SIDE-02 | Figma CL Location "Get directions"; SRS FR-PROF-07 | Stage Locations card, no directions -> change |
| CLN-SIDE-03 | Figma CL "Opening hours" and note; HD-1055 | Stage "Hours of Operation" free text (`ClinicContactSidebar.tsx`) -> change |
| CLN-SIDE-04 | HD-1054; stage | `Features` without description renders nothing: assumed, not verified -> exists, unverified |

## Figma vs SRS vs stage (kept as open questions)

- Individual reviews and star distribution in Figma vs SRS FR-DATA-11 / FR-DIR-18 (no verbatim reviews) and Sigma D-10 (own reviews not built).
- "Message" button: no messaging in SRS or stage.
- Clinic "Request appointment": design comment in Figma (a team member, 6 days old) "no design for what should this button do"; DS no clinic booking on day 1.
- Clinic claim block: SRS FR-PROV-24 clinic-as-entity registration deferred; README product question "can a clinic be claimed?".
- Hours: Google Maps enrichment is phase 2 (call 11-30); Figma note says hours are illustrative.
- Mockup errors: breadcrumb name differs from card name; "12:00 AM" after 11:30 AM; placeholder "insurance career"; clinic insurance label says "doctor"; clinic reviews mention a doctor; duplicated Patient reviews at 390 px; "Get direction" vs "Get directions"; mobile sheet titled "Request appointment" with slot booking.
- SRS blocks not in the design: sticky navigation (FR-PROF-02), highlights / pros-cons (FR-PROF-03/04), FAQs (FR-PROF-09), branch list with "Book at this location" (FR-PROF-11), "Profile data sourced from public records" disclaimer (FR-PROV-18). Covered by the open question on blocks the design lacks; Sigma D-09 (pages miss SRS layout) to be closed by the BA against the new design.

## Labels not verified in code

DOC-PAGE-05 date field (assumed absent), DOC-HERO-03 (data presence on unclaimed records), DOC-HERO-08 (HD-990), DOC-BOOK-05 (time zone used), DOC-BOOK-09 (HD-1031), DOC-ACT-02 (admin queue), CLN-SIDE-04.
