# GarlicTransfer iOS — Maintainer release operations

Release source: `jxzvyy/GarlicTransfer-iOS`.

The application includes **Updates → Developer updates → Public publishing**, where the authorized maintainer selects the **release type, version, build number and release notes**. The app dispatches the corresponding GitHub Actions workflow, tracks progress, and verifies the resulting IPA. Version and build do not have to be edited in `project.yml` for each publication.

## Publishing workflow

1. In the app, open Developer updates, verify GitHub publishing access and open Public publishing.
2. Choose **Stable** or **Prerelease**, enter the exact version and a monotonically increasing build number, and edit or generate release notes.
3. Select **Preview public update** to inspect the planned release without writing to GitHub. Select **Prepare public IPA** to build it from `release-candidate` and run the isolated publishing rehearsal. Neither step publishes a release.
4. Confirm the `tests`, `helper`, `build`, and `publishing-rehearsal` jobs pass. The prepared archive and raw IPA must match the rehearsal manifest, with a precise SHA-256 digest, version, build, source commit, and run ID.
5. Download the **exact prepared IPA**, install it using a compatible device signer, and test with disposable save backups. Return to the app and select **Verify release preflight**. This performs an independent, read-only verification of the prepared GitHub Actions run, SHA-256, and source commit; **no Ed25519 release signature is required**.
6. Select **Approve tested IPA** to acknowledge testing the exact artifact and have the app recheck the downloaded bytes and IPA metadata.
7. Configure repository Actions variable `ENABLE_PUBLIC_PROMOTION=true` and the `public-release` Environment with required reviewers. Ensure the prepared source is contained in `main`.
8. Enter `PUBLISH <SHA-256>` using the exact 64-character lowercase IPA checksum and select **Push Public Update**. The protected `promote-public.yml` workflow independently validates the preparation, SHA-256, run, source, owner gate, and confirmation before writing the release.
9. Verify the GitHub Release asset, checksum, source metadata, sideload-source JSON, and in-app public update listing. Never replay an uncertain publishing request automatically. Investigate and reconcile the GitHub release and Actions run before attempting recovery.

### Alternative: GitHub Actions

The same inputs are exposed by [iOS CI and IPA](.github/workflows/ios.yml). Run it on `release-candidate` with `release_type=stable` (or `prerelease`), `marketing_version`, `build_number`, `release_notes`, and `prepare_public_build=true`. The resulting rehearsal produces `prepared-update.txt` and a read-only preflight run produces `promotion-preflight.json`. **Publish verified IPA** on `main` accepts the preparation run ID and the exact `PUBLISH <SHA-256>` confirmation after Environment approval.

Normal branch pushes run CI and create ad-hoc-signed IPA Actions artifacts for development. These are not public releases. The IPA must be re-signed for installation on a device. Ad-hoc code signing is separate from the **removed Ed25519 release-metadata signing step**.

## Build and release safeguards

- Source and job identity are pinned to the exact GitHub Actions preparation run.
- The IPA is checked against the SHA-256 digest in prepared metadata, raw artifact inventory, and public release checksum.
- Publication checks main-branch ancestry, the protected Environment, the owner-controlled enabling variable, and the exact confirmation.
- A previous uncertain attempt remains locked until reconciled rather than being automatically retried.
- Public README files are finished-product documentation. Keep temporary build status and publishing instructions here; do not add development progress or build numbers to public README files.

The restored release workflows require a successful native iOS CI build and actual device validation before a specific IPA can be considered release-ready.
