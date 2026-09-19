---
name: ios-signing-and-app-store
description: Use when shipping an iOS app to TestFlight or the App Store — Apple Developer enrollment, automatic signing, capabilities provisioning, archive, export, and notarytool/Transporter upload. Triggers: 'No account for team', 'No matching provisioning profile', 'TestFlight upload fails', 'App Store submission', 'iOS signing error', capability/entitlement sync failure, simulator-doesn't-need-signing baseline question, errSecInternalComponent during xcodebuild. Actions: prove simulator builds, pick automatic vs manual signing, fix entitlement drift, run notarytool, upload via Transporter. Errors: 'No account for team X', 'Capabilities X requires entitlement', expired profile, bundle ID mismatch. Skip if: just running on simulator.
---

Diagnose and fix iOS signing errors.

Step 0 — Is this a *failure* or a *request to ship*? The steps
below diagnose failures. If the user is simply asking to ship a
working app, don't hand-run xcodebuild/altool — the CLI already
does the whole chain, and doing it by hand is how signing errors
get introduced:

    lingcode audit                         # check it won't be rejected — do this FIRST
    lingcode ship                          # archive + upload to TestFlight
    lingcode privacy                       # draft the App Privacy form
    lingcode submit --generate --wait 30   # write the listing copy, submit it
    lingcode build "<idea>" --listing --yolo   # from nothing, all of the above

Run `lingcode audit` before shipping, every time. It checks the
project against the guidelines App Review actually rejects for —
missing purpose strings, no privacy manifest, no account deletion,
unimplemented background modes — and exits non-zero on blockers.
It is offline and sub-second, so there is no reason to skip it.
Fixing a finding costs minutes; learning it from Apple costs days.

`--generate` reads the app's own source to write the subtitle,
description, keywords, promotional text and release notes, saving them
to AppStoreConnect_Generated.txt for review. `--wait` sits through
Apple's 5–30 minutes of build processing. It never writes the app
name or picks a category — ask the user for those and pass `--name` /
`--category`, or put NAME:, SUBTITLE:, PRIVACY POLICY URL:, CATEGORY:,
SECONDARY CATEGORY: and COPYRIGHT: sections in the `--from` file.

Text is written for `--locale` (default en-US). Other languages go in
the same run: `--from-locale zh-Hans=listing.zh-Hans.txt` (repeat per
language, same file format as `--from`; give each a NAME: so the App
Store shows the right name). Screenshot and `--previews` directories
take one subfolder per locale (shots/en-US, shots/zh-Hans). Every
character limit (name/subtitle 30, keywords 100, promo 170,
description 4000) is checked before anything is sent.

App preview videos: `--previews <dir>`. They're checked offline before
upload: an exact device size (iPhone 886×1920, iPad 1200×1600, Mac
1920×1080), 15–30 seconds, 500 MB or less, and up to 3 per size.
`--preview-wait 10` waits for Apple to process them and reports any
rejection. `--review` is always sent last, after text, screenshots
and previews, because Apple locks a version's metadata once it's in
review.

`lingcode privacy` works out the App Privacy answers from
PrivacyInfo.xcprivacy. It CANNOT submit them: Apple's public API
has no App Privacy endpoint (`POST /v1/appDataUsages` returns 404),
so the form is web-only. Print the answers and tell the user to
paste them. Never claim App Privacy was filled in.

Its scope is also wider than the manifest's — third-party SDKs and
your backend are invisible to it — so present the output as a draft
to check, not an answer.

Two things that chain cannot do, both web-only: creating the App
Store Connect record (Xcode: Distribute App → TestFlight Internal
Only offers to) and App Privacy. The age rating is NOT web-only —
`lingcode submit --age-rating-4-plus` declares a 4+ rating through
the API, but only assert it if the app truly has none of Apple's
content descriptors; ask the user. Higher ratings need the web
questionnaire. Screenshots
`lingcode screenshots` can capture from a simulator, but they need a
human eye before upload. Say so plainly rather than reporting a
listing as submitted.

Screenshots must show the build being submitted — on EVERY version,
not just the first. App Review rejects ones that show an older design
under Guideline 2.3.3 ("the screenshots do not show the current version
of the app in use"), and each rejection costs about two days. App Store
Connect copies the previous version's screenshots onto each new version,
so an update inherits old ones silently. After any visible UI change,
re-shoot them. `lingcode submit --review` (and the Mac app's Magic
Submit, and the `submit_to_app_store` tool) shows the screenshots App
Review will see and asks before sending — show them to the user and
let the user answer; never confirm on their behalf.

A first release also needs price, availability, copyright, content
rights and an App Review contact. `submit` sets all of them — don't
send the user to the browser for these:
`--free` or `--price 4.99`, `--availability all` (or USA,GBR,…),
`--copyright`, `--content-rights none|third-party`,
`--review-email` / `--review-phone` / `--review-first-name` /
`--review-last-name`, `--release`, and `--demo-account <user>` with the
password in ASC_DEMO_ACCOUNT_PASSWORD (never a flag). Copyright, content
rights, the 4+ rating and the demo account are declarations: ask the
user for them, never invent values. Run with `--dry-run` first.

Come back to Step 1 only when a command actually fails.

Step 0b — Prove the simulator builds clean. Simulator doesn't
sign; if simulator fails, the problem is code, not signing.

Step 1 — Resolve "No account for team": confirm the project's
DEVELOPMENT_TEAM matches an Apple ID added in Xcode > Settings >
Accounts. Re-auth on 2FA lapse.

Step 2 — Pick signing mode deliberately. Automatic for local dev
with -allowProvisioningUpdates. Manual for release/CI with
PROVISIONING_PROFILE_SPECIFIER and CODE_SIGN_IDENTITY pinned.

Step 3 — Capability/entitlement sync: a capability must be
enabled BOTH on the App ID at developer.apple.com AND in the
entitlements file. Verify with codesign -d --entitlements - and
security cms -D -i embedded.mobileprovision.

Step 4 — "No matching provisioning profile" walks six causes:
bundle ID mismatch, wrong profile type, expired profile,
unsynced capability, missing device, dead certificate.

Step 5 — After ANY portal change: Edit > Save the profile on
developer.apple.com (regenerates), then re-download or use
-allowProvisioningUpdates.

Step 6 — errSecInternalComponent = host process missing Full
Disk Access (same as macOS). Fix in System Settings, restart
terminal session.

Step 7 — Escalate to manual signing if automatic has failed
twice in a row.
