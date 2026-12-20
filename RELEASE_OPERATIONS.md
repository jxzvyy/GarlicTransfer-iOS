# GarlicTransfer iOS — Maintainer release operations

This document describes the release controls for `jxzvyy/GarlicTransfer-ios`. Keep build and release status here rather than in the public README.

## Workflows

- [iOS CI and IPA](.github/workflows/ios.yml): on pushes to `main`, `developer`, and `release-candidate`, runs tests, cross-compiles the pinned GPL local helper, builds the iPhone/iPad app with Xcode 26.3, ad-hoc signs the compiled app, and validates and uploads versioned IPA artifacts. A pull request runs tests and helper checks but does not publish.
- [Publishing permission check](.github/workflows/publishing-permission.yml): accepts a GitHub workflow dispatch as a non-publishing permission probe.
- [Signed public promotion](.github/workflows/promote-public.yml): verifies a prepared, owner-signed IPA and publishes it only after the required confirmation and owner gate.

An ad-hoc signed IPA still needs to be signed for the installer's device by a trusted signing app. No private Apple certificate or private Ed25519 update-signing key is committed to the repository.

## Prepare a stable 0.4.30 release

1. Ensure `release-candidate` contains the exact source already in `main`. Do not prepare from a source commit that is not an ancestor of `main`.
2. From Actions, run **iOS CI and IPA** on **release-candidate**, with `release_type=stable`, `marketing_version=0.4.30`, `build_number` greater than previously issued builds (for example, `540`), `prepare_public_build=true`, `preview_only=false`, `update_readme=false`, and release notes appropriate to the changes.
3. Confirm **tests**, **helper**, **build**, and **publishing-rehearsal** succeeded. Verify the raw IPA artifact and its `publishing-rehearsal/manifest.json` share the same version, build, SHA-256 and source commit.
4. Install and test **the exact prepared IPA** using disposable save backups. Confirm downloads, uploads, processing, updater detection and data preservation. Building successfully does not substitute for device verification.
5. Download the **raw `update-signing.txt`** artifact from that run. On your trusted machine, check its 11 fields against the approved IPA and sign it using the **existing** private Ed25519 update key corresponding to `App/Resources/UpdateSigningKeys.txt`:

   ```sh
   openssl pkeyutl -sign -rawin -inkey /secure/path/garlic-update-key.pem \
     -in update-signing.txt -out update-signature.bin
   openssl base64 -A -in update-signature.bin
   ```

   The Base64 signature is safe to submit as release proof. Never submit the private signing key or its passphrase.
6. Trigger **iOS CI and IPA** on **release-candidate** with `promotion_check_run` set to the preparation run ID and `promotion_check_signature` set to the Base64 signature. Check that its **promotion-check** job succeeds and that the `promotion-preflight.json` raw artifact identifies the exact run, source and digest.
7. In repository Settings → Secrets and variables → Actions → Variables, set `ENABLE_PUBLIC_PROMOTION=true` only when ready to publish. Configure the `public-release` Environment with required reviewers and any additional deployment protections.
8. Trigger **Publish verified IPA** on **main** with `prepared_run` equal to the preparation run ID, `update_signature` equal to the verified Base64 signature, and `confirmation` equal to `PUBLISH <SHA-256>` (replace the placeholder with the exact 64-character lowercase IPA digest). Confirm the Environment approval and let the workflow validate and publish. Do not rerun blindly after a partial failure. Inspect the release and follow the explicit recovery process.
9. Verify the public `v0.4.30` release contains the exact `GarlicTransfer-iOS-0.4.30-b<build>.ipa`, its matching `.sha256`, `sideload-source.json`, and `altstore-source.json`. Check the release's signed metadata and test the app's public update check.

## Automated artifacts

A successful normal push produces an Actions archive named `GarlicTransfer-iOS-<version>` with `GarlicTransfer-iOS-<version>.ipa` inside, plus a raw single-file IPA artifact with the same `.ipa` filename. Release preparations additionally produce `-b<build>` archives and raw files. The app uses these exact artifact names for its authenticated Actions update channel.

The release-specific `update-signing.txt` and `promotion-preflight.json` use raw, unarchived artifacts. They must be byte-for-byte identical to their matching preparation outputs. Never treat an ordinary zipped Actions artifact as raw update metadata.

## Repository configuration

Actions must be enabled. The workflows require permission to read Actions artifacts; the public promotion workflow requires `contents: write`. The repository's `public-release` environment must be configured to require human approval before production publishing. The app's developer publishing panel uses a repository-scoped GitHub token with Actions read and workflow dispatch permissions. Public update checking does not require that token.

Public release metadata uses a separate Ed25519 signature from the ad-hoc code signature. Both integrity controls are necessary for the app's verified public updater.

## Recovery and limitations

The restored workflow has not passed a new native CI run or exact-IPA device test until its GitHub Actions run reports success and the tested artifact is approved. If compilation, helper packaging, signing, or an integrity check fails, stop and fix the underlying issue before publication. Never move a published tag or replace an IPA without checking the existing release and the release script's recovery safeguards.
