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

    lingcode ship                          # archive + upload to TestFlight
    lingcode submit --generate --wait 30   # write the listing copy, submit it
    lingcode build "<idea>" --listing --yolo   # from nothing, all of the above

`--generate` reads the app's own source to write the description,
keywords, promotional text and release notes, saving them to
AppStoreConnect_Generated.txt for review. `--wait` sits through
Apple's 5–30 minutes of build processing.

Three things that chain cannot do, all one-time and web-only:
creating the App Store Connect record (Xcode: Distribute App →
TestFlight Internal Only offers to), screenshots, and App Privacy
plus Age Rating. So it never passes --review. Say so plainly
rather than reporting a listing as submitted.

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
