# Working notes: 09-sign-in, 10-patient-account

Sources per rule and code evidence for the labels. Code paths live only here. Code roots: `code/frontend` (stage), `code/backend/web_app` (stage). Figma: file HLTHNC_upd-13-oct, page Ui Screens 189-122; frame node ids not readable (logged-out viewer). Screenshots under `scratchpad/figma/`.

## 09-sign-in

| Rule | Source | Label evidence |
|---|---|---|
| AUTH-LOGIN-01 | Figma "Log in / Sign up with colour variations", Frame 2087326221 (auth/00.png, auth/01.png); mobile-auth/01.png | change: stage page has "Sign In", "Continue with Google/Apple", "or with email", "Forgot?", "No account? Sign Up" (`frontend/messages/en.json` LoginPage; `src/app/[locale]/(auth)/login/page.tsx`) |
| AUTH-LOGIN-02 | Figma desktop, Tablet 1024 / Login-page, Mobile 390 / Login-page | change: stage is a centred card on a plain background (login/page.tsx) |
| AUTH-LOGIN-03 | Figma (no role choice on Log in); SRS FR-AUTH-02 had Patient/Provider buttons | exists: login/page.tsx has no role choice; `roles` keys in en.json unused there |
| AUTH-LOGIN-04 | SRS FR-AUTH-04 | exists: `redirectToRoleHome` in login/page.tsx, `getRoleHomeRoute` in `src/shared/constants/auth-routes` |
| AUTH-LOGIN-05 | stage | exists: one message "Invalid email or password." (en.json `LoginPage.form.invalidCredentials`); backend `apps/authentication/serializers.py` raises one AuthenticationFailed |
| AUTH-LOGIN-06 | Figma footer links | new: no /terms or /privacy link in `(auth)` or `features/sign-up` |
| AUTH-LOGIN-07 | Figma | exists: sign-up link and ForgotPasswordModal in login/page.tsx |
| AUTH-REG-01 | Figma "Create your account", login-page frame (auth/00.png right); tablet/mobile in mobile-auth/01.png | change: stage is two steps, role cards then form (`src/app/[locale]/(auth)/sign-up/page.tsx`, `features/sign-up/components/RoleSelectionStep.tsx`) |
| AUTH-REG-02 | Figma toggle "User" / "Provider"; SRS FR-AUTH-01 role cards | change: stage step 0 = role cards (`ROLE_CARD_CONFIG` patient, provider in `features/sign-up/configs/roles.tsx`) |
| AUTH-REG-03 | Figma toggle; 04-for-providers PROV-LAND-04 | exists: `?role=provider` deep link in `features/sign-up/hooks/useSignUpFlow.ts` |
| AUTH-REG-04 | Figma fields; SRS FR-AUTH-04a | exists: patientSchema in roles.tsx (first/last name 2-50 letters, password_confirm refine "Passwords must match") |
| AUTH-REG-05 | stage | exists, partly verified: backend refuses duplicate email (`apps/user/serializers.py` ~370 "already exists"); "offered to log in" seen only for Google/Apple texts (en.json SignUpPage.googleAccountAlreadyExists). Not verified for email sign-up. |
| AUTH-REG-06 | SRS FR-AUTH-03a | exists: en.json "Account created successfully, please check your email"; confirm page `src/app/[locale]/(auth)/sign-up/confirm/[id]/page.tsx`; backend reset refuses inactive users (EmailNotConfirmedException) |
| AUTH-REG-07 | Figma | exists |
| AUTH-SOC-01 | Figma Google + Apple buttons; SRS FR-AUTH-03 | exists: `useGoogleLogin`, `useAppleLogin` in login/page.tsx; `features/sign-up/hooks/useAppleSignUp.ts` |
| AUTH-SOC-02 | Sigma E-01; WBS HSP0190 / HSP0007 row; HD-1103 | fix |
| AUTH-SOC-03 | Sigma E-02; HD-1113 | fix |
| AUTH-SOC-04 | Sigma N-01; HD-1220 | fix |
| AUTH-SOC-05 | stage | exists: en.json SignUpPage.googleAccountAlreadyExists / appleAccountAlreadyExists |
| AUTH-PWD-01 | SRS FR-AUTH-04a, FR-AUTH-10 | exists: shared `src/shared/schemas/password.ts` (min 8, lower, upper, digit, special, no spaces); backend AUTH_PASSWORD_VALIDATORS in `config/settings.py` ~342 (min 8, lower, upper, special) |
| AUTH-PWD-02 | SRS FR-AUTH-04a real-time validation | exists: zod messages shown per rule (password.ts). Real-time display not checked in UI. |
| AUTH-RST-01 | Figma "Reset your password" frame (reset-password/01.png left) | change: stage modal "Reset your password", "Send verification code" (en.json LoginPage.forgotPassword.emailStep; `login/_components/ForgotPasswordModal.tsx`) |
| AUTH-RST-02 | Figma Frame 2087326222 "Check your email" | exists in substance: stage code step "Verify your identity", "We sent a 6-digit code to {email}", Resend, Change (en.json codeStep) |
| AUTH-RST-03 | Figma disabled "Verify code" | change: stage shows error "Please enter all 6 digits." instead of disabling (ForgotPasswordModal.tsx l.109) |
| AUTH-RST-04 | Figma | exists: resend + change email in ForgotPasswordModal.tsx (RESEND_COOLDOWN in `_constants/resetFlow`) |
| AUTH-RST-05 | SRS FR-AUTH-04 (reset); no Figma frame | change: stage signs the user in on a correct code with no new password step (login/page.tsx ~l.408 onVerify; backend `ForgotPasswordView.get` returns auth response, `apps/authentication/views.py` ~1197) |
| AUTH-RST-06 | Sigma E-03; HD-1104 | fix: backend looks the code up globally by value, not by email (`ConfirmCode.objects.filter(code=code, ...)` in ForgotPasswordView.get); code is randint 111111..999999 (`apps/core/utils.py` ~56) |
| AUTH-RST-07 | Sigma E-03; HD-1104 | fix: no attempt counter on code check |
| AUTH-RST-08 | Sigma N-05; HD-1221 | fix: one ConfirmCode per user is overwritten on resend (utils.py ~53); code deleted after use in ForgotPasswordView.get, but N-05 reports reuse across purposes |
| AUTH-RST-09 | Sigma N-05; HD-1221 | fix: same ConfirmCode model used for reset, email confirmation and account deletion (`apps/user/services/account_deletion.py` ~95, `apps/user/views.py` ~2056) |
| AUTH-RST-10 | SRS FR-AUTH-04 (link 60 min) | change: stage UI says "valid for 10 minutes" (en.json codeStep.info) but backend sets 3 hours (`apps/core/utils.py` ~57). Value is an open question. |
| AUTH-LOCK-01 | SRS FR-AUTH-07 (5 / 15 min); WBS HSP0125 | exists: backend `LOGIN_MAX_ATTEMPTS=5`, `LOGIN_LOCKOUT_DURATION=900` (`config/settings.py` ~678); per-email lock in serializers.py ~43-70; frontend mirror MAX_FAILED_LOGIN_ATTEMPTS in login/page.tsx; message "Too many failed attempts. Your account is temporarily locked." |
| AUTH-LOCK-02 | SRS FR-AUTH-07 | exists: `send_account_locked_email` (`apps/core/utils.py` ~130) called on lock |
| AUTH-LOCK-03 | Sigma N-14; HD-1225 | fix: lock is keyed by email only, so anyone can lock any account |
| AUTH-LOCK-04 | stage | exists: serializers.py ~79-80 clears attempts and lock on success |
| AUTH-SES-01 | SRS FR-AUTH-06; WBS HSP0125 "Check: one active session" | change (not verified): no code found that ends earlier sessions at log in; refresh token created per log in (`apps/core/auth.py` ~307). Label could be exists if QA proves otherwise. |
| AUTH-SES-02 | Sigma N-06; HD-1229 | fix: logout blacklists outstanding refresh tokens (serializers.py ~263) but Sigma reports access token blacklist ineffective |
| AUTH-SES-03 | Sigma D-03; HD-1228 | fix |
| AUTH-SES-04 | Sigma D-03; HD-1228; SRS FR-AUTH-10 confirmation email | fix: no password changed email found in `apps/user/views.py` change_password (~1216) |
| AUTH-SES-05 | stage | exists: access 15 min, refresh 30 days (`config/settings.py` ~126-127). Values kept out of the page; session length is an open question. |

Not turned into rules: Sigma E-16 (PBKDF2 vs bcrypt, HD-1232) is mechanics with no observable behaviour. Sigma N-03 (guest booking code, HD-1227) belongs to Booking. E-05 / N-02 belong to admin.

## 10-patient-account

| Rule | Source | Label evidence |
|---|---|---|
| ACC-SET-01 | Figma 07-10 settings modal (profile-settings/01-03.png) | change: stage is a page "My Profile" at /settings (`src/app/[locale]/(patient-pages)/settings/page.tsx`) |
| ACC-SET-02 | Figma Mobile 390 / Account settings (mobile-profile-settings/01.png) | new |
| ACC-SET-03 | Figma "Cancel" | new: stage tracks changes (`isFormChanged` in PersonalInfoSection.tsx) but has no Cancel |
| ACC-PER-01 | Figma 07 | change: stage fields first/last name, DOB, phone, email change (`features/profile-settings/components/PersonalInfoSection.tsx`); no Location |
| ACC-PER-02 | mvp-scope "Removed: Language choice in the account"; Figma shows "Language" = "English" with a comment | change: Figma has the field; stage personal info has no language field (provider sign-up has "Language *") |
| ACC-PER-03 | SRS FR-PAT-10 "Save Changes button with confirmation feedback" | exists |
| ACC-PER-04 | SRS FR-AUTH-05; WBS HSP0125 "Check: email change via verification" | exists: "Verification link sent! Check your new email to confirm the change." (PersonalInfoSection.tsx ~235) |
| ACC-PER-05 | stage | exists: `apps/user/serializers.py` ~372 "already exists on the website" |
| ACC-PHO-01 | Figma 11 Profile photo / Upload (profile-settings/04.png) | change: stage AvatarEditor without a separate dialog (`features/profile-settings/components/AvatarEditor.tsx`) |
| ACC-PHO-02 | Figma hint "JPG or PNG · Up to 5 MB" | change: stage accepts JPG, PNG, WebP up to 5 MB (`features/profile-settings/constants/avatar.ts`, `utils/validateAvatarFile.ts`) |
| ACC-PHO-03 | Figma 12 Profile photo / Crop | new: no crop or zoom in `features/profile-settings` |
| ACC-PHO-04 | Figma 13 Profile photo / Saved | change: success text differs; no crop |
| ACC-PHO-05 | Figma initials avatar | exists: AvatarEditor shows initials (not re-read line by line) |
| ACC-SEC-01 | Figma 08 Settings modal / Security | change: stage PasswordSection on the page (`components/PasswordSection.tsx`) |
| ACC-SEC-02 | SRS FR-AUTH-10 | exists: `apps/user/views.py` change_password ~1216, "Current password is entered incorrectly" |
| ACC-SEC-03 | stage | exists: change_password refuses new == old (`user.check_password(new_password)`) |
| ACC-SEC-04 | Sigma D-03; HD-1228 | fix |
| ACC-NTF-01..04 | Figma 09 Settings modal / Notifications; README phase 2 "Notification bell and browser notifications" | new: no notification preferences in `features/profile-settings` or user model |
| ACC-PRV-01 | Figma 10 Settings modal / Privacy | new as a tab |
| ACC-PRV-02 | Figma "Request export"; SRS NFR "Access / correction / deletion processes must be operationalised" | new: no export found |
| ACC-PRV-03 | Figma "Manage history" | new in settings; chat pin/delete exists in the chat sidebar (`features/chat/hooks/useChatActions.ts`, useChatHistory.ts) |
| ACC-PRV-04 | SRS FR-PAT-13; WBS HSP0128 | exists: DeleteProfileSection "verification code to your email" (`components/DeleteProfileSection.tsx`, `features/delete-account`), code valid 3 h (`apps/user/services/account_deletion.py` ~95) |
| ACC-PRV-05 | SRS FR-PAT-13 | exists, not verified in code: what is removed and the "Deleted User" label taken from SRS; photo removal added by analogy. QA check HSP0128 covers it. |
| ACC-PRV-06 | Sigma E-20; WBS HSP0193 / HSP0016; HD-1124 | fix |
| ACC-BKM-01 | Figma Bookmarks, screen-height-960px #1 and #2 (bookmarks/01.png) | new: stage has a "Bookmarked (N)" tab in search results (`features/find-local-care/providers/components/ProviderViewToggle.tsx` ~70); avatar menu links to `/find-local-care/providers?tab=bookmarked` (`src/shared/ui/layout/Header/components/AvatarMenu.tsx` ~56) |
| ACC-BKM-02 | Figma "3 saved doctors", "Recent" | new |
| ACC-BKM-03 | Figma doctor cards | change: stage shows the regular provider card in the Bookmarked tab |
| ACC-BKM-04 | Figma clinic cards; mvp-scope "Cut if it costs too much: Clinic bookmarks" | new: "bookmarking is not available for clinics yet" (`features/find-local-care/clinics/components/ClinicResultCard.tsx` ~17) |
| ACC-BKM-05 | stage | exists: bookmark toggle on provider cards (`features/find-local-care/profile/HeroSection/BookmarkButton.tsx`, ProviderCard.tsx) |
| ACC-BKM-06 | Figma map with pins | new |
| ACC-BKM-07 | SRS FR-PAT-11; FC-LAND-08 | exists: guest on Bookmarked tab is sent to /sign-up (ProviderViewToggle.tsx ~74) |
| ACC-APT-01 | SH-HDR-04; mvp-scope "appointments reachable from the account menu"; SRS FR-PAT-04 | exists: `/booked-appointments` (`src/app/[locale]/(patient-pages)/booked-appointments/page.tsx`), AvatarMenu "myBookings" |
| ACC-APT-02 | stage | exists: en.json BookedAppointments.status pending/confirmed/cancelled/expired, card.reason |
| ACC-APT-03 | SRS FR-PAT-04/05 | exists: en.json BookedAppointments.card.cancel, CancelAppointmentModal |
| ACC-APT-04 | stage | exists: en.json BookedAppointments.empty |

## Mockup contradictions moved to open questions

- Reset: "we'll send you a link", "Send Reset Link", "Send new link? Try another method" vs a 6-digit code screen.
- Create your account: "Last name" placeholder "Your first name".
- Password hint "Use at least 12 characters, including letters and numbers." vs SRS and stage (8, upper, lower, digit, special).
- Personal details: "Language" field vs mvp-scope removal; "Location" field vs SRS FR-PAT-10 (location is not stored).
- Notifications: "Browser notifications" switch vs phase 2.
- Privacy & data tab shows "Cancel" / "Save changes" with nothing to save.
- Avatar menu Opt 3 in "Log In" section lists "Account settings", "Saved providers", "Recent chats", "Sign out"; SH-HDR-04 owns the menu (not restated here).
- Stage reset code: UI says 10 minutes, backend gives 3 hours, SRS says 60 minutes for a link.
