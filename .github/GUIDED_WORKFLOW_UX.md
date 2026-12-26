# Usability refinement — guided workflows

> **Status: approved concept, not implemented.** The maintainer liked the interactive demonstration on December 26, 2026. This document preserves the direction, interaction details, complete standalone SwiftUI demonstration, implementation plan and a reusable development prompt. It is not authorization to implement the feature now.

## 1. Objective

Keep GarlicTransfer's existing design. Users like the appearance, but some become confused about what to do next, how to connect their console, where their saves are, and what each operation means. Improve discoverability and clarity without a visual redesign, a second "beginner mode", or removal of features.

The app should guide the user through the next relevant action rather than expect knowledge of the entire save-transfer workflow. Existing users should be able to ignore or dismiss guidance and continue using their normal workflow.

### Preserve

- Current layouts, themes, skins, fonts, accent colors, icons, navigation and iPhone/iPad behavior.
- Existing Home, Saves, Activity and Settings tabs, operation screens and review sheets.
- All current features, local/remote processing choices, authorization and pairing behavior, save data, queue history, preferences and credentials.
- Existing localization, privacy handling, accessibility, distribution and updater behavior.

### Do not introduce

- A mandatory onboarding wizard, forced sequence, modal on every launch, duplicate save library or duplicate processing implementation.
- Large explanatory panels on every screen, gratuitous badges, nested cards or a replacement color palette.
- Fake connection, worker, transfer or queue success in production.
- New network requests simply to calculate a guidance state; speculative retries; changes in save integrity or remote job acceptance semantics.

## 2. Approved demonstration

The concept renders a compact Home screen with a console status row, a dismissible Getting started card, a subtle four-segment progress indicator, two prominent download/upload shortcuts, optional operation help, a compact queue summary and the existing tab destinations.

Illustrative dark colors were background #101012, surface #202023, divider #38383c and green accent #70bb91. These are reference values for the demonstration only; production must use the selected theme/skin and its appearance overrides. The demo is not a measurement of the actual app layout.

```text
GarlicTransfer                           (?)
PlayStation 5            Not connected   Connect

Getting started                           (×)
━━━━  ━━━━  ━━━━  ━━━━
○ Connect your PS5
○ Download your saves
○ Manage your saves
○ Upload to PS5

Quick actions
↓ Download Saves     Copy saves from your PS5.     ›
↑ Upload Saves       Transfer saves to your PS5.   ›

Queue                                  No active jobs

Home           Saves           Activity           Settings
```

After a successful download, contextual guidance can surface a compact operation chooser where appropriate:

| Operation | Suggested plain-language explanation |
|---|---|
| Decrypt | Make a compatible protected save editable. |
| Encrypt | Prepare a compatible edited save for console use. |
| Resign | Prepare a compatible save for another account. |
| ReRegion | Prepare a compatible save for a different regional title ID. |

These descriptions are starting copy, not promises of compatibility. Confirm operation-specific requirements in the actual flows. Import, existing saves, and processing without a connected console must remain available when supported. Do not make successful console pairing a prerequisite for unrelated local/hosted processing. A direct upload path need not force an unnecessary processing step.

### Interactions

- Connect takes a new user into the existing discovery/pairing flow. Show checking, approval required, connected, disconnected and failure states accurately. The simulation toggles a Boolean only.
- Download opens the existing download flow. On a verified result, the next suggested step becomes managing saves.
- Manage opens the existing Saves experience or an appropriate operation selection; show descriptions only when useful. Continue with the selected operation leads to its **existing** review flow, not directly to a submission.
- Upload opens the existing upload review. After verified completion, the guide can disappear. It must not infer success from a button tap, request acceptance, timeout or pending result.
- The close action dismisses the guide without changing application state. Help restores it on demand; persist the user's dismissal across launches. Make restarting guidance independent from resetting pairing, credentials, saves or settings.
- Queue summary remains compact and accurate. Distinguish waiting, processing, unavailable status, completed, confirmed failed and blocked/limited where the current model supports those states. Link to the existing queue/activity screen.
- Existing shortcuts never become disabled merely because the guide shows a different step.
- The progress display is a suggested path, not a requirement to complete every operation. Do not show a false checkmark or percentage for actions that were skipped.
- Use a short next-action label and a meaningful blocked-state explanation. Do not put long instructions into the main navigation.

## 3. Screen-by-screen requirements

| Surface | Refinement |
|---|---|
| Home | Optional compact getting-started guidance and clear action labels; keep existing Home content and selected theme. |
| Console connection | Explain what discovery, pairing approval and connectivity mean; offer the appropriate existing action. |
| Download | Explain where the original copy is stored and how to find it; never change original-save handling. |
| Saves | Distinguish imported/original, decrypted, encrypted and processed results using existing actual metadata. Give empty states a useful next action. |
| Processing | Add concise collapsible help beside technical terms. Preserve selection, account and title review, operation validation, and batching. |
| Upload | Clarify destination console, account, title and selected items; show review before transfer. Never claim a result is usable before the available evidence supports that claim. |
| Activity/Queue | Say what is happening, whether user action is required, and where to resume existing work. Keep diagnostic identifiers and error recovery available. |
| Settings | Keep existing navigation. Add optional reopening of the guide; consider clear grouping of everyday and advanced controls only where supported by user feedback. |
| Errors | Use plain-language cause, actionable next step and an optional technical detail/diagnostic code. An uncertain remote submission is not a confirmed failure; do not recommend a second submission. |

## 4. Production integration map

Repository inspected at developer commit `895fb8d7744bb9442400bbfcd531851efd242bd6`. This is historical context, not the future implementation base. Always inspect the latest live developer branch before implementation.

- `App/GarlicTransferApp.swift`: existing long-lived Model, app shell, ContentView and workflow entry points. Find current Home rendering and tab routing before adding UI.
- `App/WorkflowUtilities.swift`: MobileTheme, AppearanceMode and shared workflow utilities. Use actual theme/skin resolution and native accessibility conventions instead of the demonstration's hard-coded palette.
- `App/NativePairing.swift`, `App/LANDiscovery.swift`, `App/NativeDownload.swift`, `App/NativeUpload.swift`, `App/ConsoleUploadContext.swift`: existing transfer paths; do not replace.
- `App/UploadLibrary.swift`, `App/SaveImportSnapshot.swift`, `App/RegionView.swift`, `App/PublicSaveLibrary.swift`: inspect current save selection, import, region and publication UI before adjusting explanatory copy.
- `Sources/GarlicCore/SaveWorkspace.swift`, `QueueProcessing.swift`, `QueueResultCommit.swift`, `SaveOwner.swift`: preserve storage and processing semantics. Add read-only presentation adapters only when needed.
- `App/AppLocalization.swift` and all five localization resource directories: localize every new visible string and accessibility label (en, es, fr, pt-BR, zh-Hans). Use existing dynamic message localization and run `python3 Scripts/AuditLocalization.py`.
- `App/PrivacyMode.swift`, `App/LocalSkins.swift`, `App/AppFontSettings.swift`, `App/EBTTheme.swift`: preserve all privacy, skin and typography settings.
- Read [MAINTAINER_GUIDE.md](MAINTAINER_GUIDE.md) for navigation ownership, storage, localization, queue recovery, physical testing and IPA verification.

Maintain one navigation owner. Keep typed routes and stable identity; never replace a NavigationStack because of a polling tick, queue event or guidance change. Use existing routing/closures to open actual destinations. Do not store transient UI state in the save workspace, queue manifest or Keychain.

### Suggested state architecture (not a required schema)

Use a small, pure presentation model derived from existing verified snapshots. Keep a separate, uniquely named, versioned preference for dismissing the guide (e.g. garlic.guidance.dismissed.v1). A persisted dismissal does not prove transfer completion. On first launch of an eligible app version, display guidance only if helpful; established users with existing progress should not be forced into onboarding. Do not infer the user's experience from an empty library alone; storage may be unavailable.

Prefer a data structure distinguishing verified, pending, unavailable, skipped/not-applicable and not-started outcomes. The meaning of verification must come from the actual workflow. Model a recommended next action independently of those outcomes. Avoid persisting live connection status or resetting progress on background refresh. Keep state changes on the main actor and avoid creating new service requests.

Optional future work: after implementation, ask users unfamiliar with the app to complete a normal task without intervention; observe where they hesitate. Compare time to first successful download and avoid introducing privacy-invasive analytics.

## 5. Complete standalone SwiftUI demonstration

This is a portable SwiftUI translation of the approved interactive concept, suitable for a temporary mock screen or a clean Xcode SwiftUI project. It uses only local simulated state and does not import GarlicCore, access any files, connect to anything, or modify the repository's live app. It intentionally models just the approved interactions; Settings and Activity are placeholder destinations. Production integration must use existing app views, real state, colors, routes and localized copy. This sample has not been compiled in an iOS simulator; verify it before using it. The code below is the entire reference view plus preview, not a production patch.

```swift
import SwiftUI

struct GuidedWorkflowDemo: View {
    private enum Step: Int, CaseIterable {
        case connect, download, manage, upload

        var title: String {
            switch self {
            case .connect: return "Connect your PS5"
            case .download: return "Download your saves"
            case .manage: return "Manage your saves"
            case .upload: return "Upload to PS5"
            }
        }
    }

    private enum Operation: String, CaseIterable {
        case decrypt = "Decrypt"
        case encrypt = "Encrypt"
        case resign = "Resign"
        case reRegion = "ReRegion"

        var explanation: String {
            switch self {
            case .decrypt: return "Make a compatible protected save editable."
            case .encrypt: return "Prepare a compatible edited save for console use."
            case .resign: return "Prepare a compatible save for another account."
            case .reRegion: return "Prepare a compatible save for a different regional title ID."
            }
        }
    }

    private enum Page: String, CaseIterable {
        case home = "Home"
        case saves = "Saves"
        case activity = "Activity"
        case settings = "Settings"
        var icon: String {
            switch self {
            case .home: return "house"
            case .saves: return "folder"
            case .activity: return "waveform.path"
            case .settings: return "gearshape"
            }
        }
    }

    @State private var page: Page = .home
    @State private var helpVisible = true
    @State private var connected = false
    @State private var downloaded = false
    @State private var managed = false
    @State private var uploaded = false
    @State private var operation: Operation = .decrypt
    @State private var showOperations = false
    @State private var notice: String?
    private let background = Color(red: 16/255, green: 16/255, blue: 18/255)
    private let surface = Color(red: 32/255, green: 32/255, blue: 35/255)
    private let accent = Color(red: 112/255, green: 187/255, blue: 145/255)

    private var nextStep: Step? {
        if !connected { return .connect }
        if !downloaded { return .download }
        if !managed { return .manage }
        if !uploaded { return .upload }
        return nil
    }

    private func done(_ step: Step) -> Bool {
        switch step {
        case .connect: return connected
        case .download: return downloaded
        case .manage: return managed
        case .upload: return uploaded
        }
    }

    var body: some View {
        VStack(spacing: 0) {
            ScrollView {
                VStack(alignment: .leading, spacing: 20) {
                    HStack {
                        Text(page == .home ? "GarlicTransfer" : page.rawValue)
                            .font(.largeTitle.bold())
                        Spacer()
                        Button {
                            helpVisible = true
                            page = .home
                        } label: {
                            Image(systemName: "questionmark.circle")
                                .font(.title2)
                                .frame(minWidth: 44, minHeight: 44)
                        }
                        .accessibilityLabel("Show getting started")
                    }

                    switch page {
                    case .home:
                        consoleRow
                        if helpVisible { guide }
                        quickActions
                        if showOperations { operationChooser }
                        queueSummary
                    case .saves:
                        operationChooser
                    case .activity:
                        queueSummary
                        Text("Activity destination — demonstration only.")
                            .font(.subheadline)
                            .foregroundColor(.secondary)
                    case .settings:
                        panel {
                            Button("Show getting started") {
                                helpVisible = true
                                page = .home
                            }
                            Button("Reset demonstration") { resetDemo() }
                            Text("Existing app preferences are not part of this mock.")
                                .font(.caption)
                                .foregroundColor(.secondary)
                        }
                    }

                    if let message = notice {
                        Text(message)
                            .font(.footnote)
                            .foregroundColor(.secondary)
                            .accessibilityLabel(message)
                    }
                }
                .padding(20)
                .frame(maxWidth: 600)
                .frame(maxWidth: .infinity)
            }

            Divider()
            HStack(spacing: 0) {
                ForEach(Page.allCases, id: \.self) { destination in
                    Button {
                        page = destination
                    } label: {
                        VStack(spacing: 4) {
                            Image(systemName: destination.icon)
                                .font(.title3)
                            Text(destination.rawValue)
                                .font(.caption)
                        }
                        .foregroundColor(page == destination ? accent : .secondary)
                        .frame(maxWidth: .infinity, minHeight: 54)
                        .contentShape(Rectangle())
                    }
                    .buttonStyle(.plain)
                    .accessibilityAddTraits(page == destination ? .isSelected : [])
                }
            }
            .padding(.horizontal, 10)
        }
        .background(background.ignoresSafeArea())
        .preferredColorScheme(.dark)
        .tint(accent)
    }

    private var consoleRow: some View {
        HStack(spacing: 12) {
            Image(systemName: "gamecontroller")
                .font(.title)
            VStack(alignment: .leading, spacing: 4) {
                Text("PlayStation 5").font(.headline)
                Text(connected ? "Connected" : "Not connected")
                    .font(.caption)
                    .foregroundColor(connected ? accent : .secondary)
            }
            Spacer(minLength: 8)
            Button(connected ? "Disconnect" : "Connect") {
                connected.toggle()
                notice = connected
                    ? "Demo: console connected."
                    : "Demo: console disconnected. Mock saves kept."
            }
            .buttonStyle(.bordered)
            .frame(minHeight: 44)
        }
    }

    private var guide: some View {
        panel {
            HStack {
                Text("Getting started").font(.headline)
                Spacer()
                Button {
                    helpVisible = false
                } label: {
                    Image(systemName: "xmark")
                        .foregroundColor(.secondary)
                        .frame(minWidth: 44, minHeight: 44)
                }
                .accessibilityLabel("Dismiss getting started")
            }

            HStack(spacing: 4) {
                ForEach(Step.allCases, id: \.self) { step in
                    Capsule()
                        .fill(done(step) ? accent : Color.secondary.opacity(0.3))
                        .frame(height: 4)
                }
            }
            .accessibilityHidden(true)

            ForEach(Step.allCases, id: \.self) { step in
                Button {
                    perform(step)
                } label: {
                    HStack {
                        Image(systemName: done(step) ? "checkmark.circle.fill" :
                              nextStep == step ? "circle.inset.filled" : "circle")
                            .foregroundColor(done(step) || nextStep == step ? accent : .secondary)
                        Text(step.title)
                            .foregroundColor(nextStep == step ? .primary : .secondary)
                        Spacer()
                        if nextStep == step {
                            Image(systemName: "chevron.right")
                                .font(.caption)
                        }
                    }
                    .frame(minHeight: 44)
                    .contentShape(Rectangle())
                }
                .buttonStyle(.plain)
                .accessibilityValue(done(step) ? "Complete" :
                                    nextStep == step ? "Suggested next step" : "Not complete")
            }
        }
    }

    private var quickActions: some View {
        VStack(alignment: .leading, spacing: 9) {
            Text("Quick actions").font(.headline)
            panel {
                actionRow("Download Saves", "Copy saves from your PS5.",
                          "arrow.down.circle", step: .download)
                Divider()
                actionRow("Upload Saves", "Transfer saves to your PS5.",
                          "arrow.up.circle", step: .upload)
            }
        }
    }

    private func actionRow(_ title: String, _ subtitle: String,
                           _ icon: String, step: Step) -> some View {
        Button {
            perform(step)
        } label: {
            HStack(alignment: .center, spacing: 12) {
                Image(systemName: icon)
                    .font(.title2)
                    .foregroundColor(accent)
                VStack(alignment: .leading, spacing: 4) {
                    Text(title).font(.headline).foregroundColor(.primary)
                    Text(subtitle).font(.caption).foregroundColor(.secondary)
                }
                Spacer()
                Image(systemName: "chevron.right")
                    .font(.caption)
                    .foregroundColor(.secondary)
            }
            .frame(minHeight: 48)
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
    }

    private var operationChooser: some View {
        panel {
            Text("What would you like to do?").font(.headline)
            ForEach(Operation.allCases, id: \.self) { choice in
                Button {
                    operation = choice
                } label: {
                    HStack(spacing: 12) {
                        Image(systemName: operation == choice ? "largecircle.fill.circle" : "circle")
                            .foregroundColor(operation == choice ? accent : .secondary)
                        VStack(alignment: .leading, spacing: 4) {
                            Text(choice.rawValue).font(.headline).foregroundColor(.primary)
                            Text(choice.explanation).font(.caption).foregroundColor(.secondary)
                        }
                        Spacer()
                    }
                    .frame(minHeight: 44)
                    .contentShape(Rectangle())
                }
                .buttonStyle(.plain)
                .accessibilityAddTraits(operation == choice ? .isSelected : [])
            }
            Button {
                // Simulation only: a real app must open a review and
                // await verified completion before marking this step done.
                managed = true
                showOperations = false
                page = .home
                notice = "Demo: completed " + operation.rawValue + "."
            } label: {
                Text("Continue with " + operation.rawValue)
                    .frame(maxWidth: .infinity, minHeight: 44)
            }
            .buttonStyle(.borderedProminent)
            .foregroundColor(.black)
        }
    }

    private var queueSummary: some View {
        panel {
            Button {
                page = .activity
            } label: {
                HStack {
                    Image(systemName: "list.bullet.rectangle")
                    Text("Queue")
                    Spacer()
                    Text("No active jobs")
                        .font(.caption)
                        .foregroundColor(.secondary)
                }
                .foregroundColor(.primary)
                .frame(minHeight: 44)
            }
            .buttonStyle(.plain)
        }
    }

    private func panel<Content: View>(@ViewBuilder _ content: () -> Content) -> some View {
        VStack(alignment: .leading, spacing: 12, content: content)
            .padding(14)
            .frame(maxWidth: .infinity, alignment: .leading)
            .background(surface, in: RoundedRectangle(cornerRadius: 14))
    }

    private func perform(_ step: Step) {
        page = .home
        switch step {
        case .connect:
            connected = true
            notice = "Demo: console connected."
        case .download:
            guard connected else {
                notice = "Demo: connect your PS5 before downloading."
                return
            }
            downloaded = true
            showOperations = true
            notice = "Demo: saves downloaded."
        case .manage:
            // Processing can also start from an imported save
            // in the existing app. No console guard here.
            showOperations = true
        case .upload:
            guard connected else {
                notice = "Demo: connect your PS5 before uploading."
                return
            }
            guard downloaded || managed else {
                notice = "Demo: select a compatible save first."
                return
            }
            uploaded = true
            helpVisible = false
            notice = "Demo: upload completed. Original mock saves kept."
        }
    }

    private func resetDemo() {
        connected = false
        downloaded = false
        managed = false
        uploaded = false
        operation = .decrypt
        showOperations = false
        helpVisible = true
        notice = nil
        page = .home
    }
}

struct GuidedWorkflowDemo_Previews: PreviewProvider {
    static var previews: some View {
        GuidedWorkflowDemo()
    }
}
```

Demo notes: reset only resets local mock UI state; connect and download/upload actions are simulated; the operation chooser does not imply that production must process every download; tabs are illustrative. The SwiftUI translation improves on the original concept's simplistic numerical step state by keeping connection and mock completion separate. This is not a verified screen-for-screen reproduction of the live app. Do not copy the demonstration state into production or replace live views with this example.

## 6. Implementation sequence and acceptance criteria

1. Audit live developer screens and identify existing guidance, entry points, labels, route types, view ownership, theme helpers and state sources. Reuse rather than duplicate.
2. Identify real user confusion from reports or a walkthrough. Before changing broad layout or adding extra help surfaces, propose a minimal integration that fits the current design.
3. Add a compact optional Home guide and read-only next-action resolver. Use real states, localized strings and a dedicated dismissal preference. Keep the existing route and action owners.
4. Add concise inline operation descriptions, actionable empty states and improved error wording where they remove genuine friction. Do not repeat help text in every screen.
5. Test isolated state resolution and preference migration, then native UI, accessibility, localization, save integrity and navigation regressions. Review every changed file.
6. Commit only approved changes to developer. Keep version unchanged unless explicitly approved. Run the existing GitHub Actions pipeline, verify the actual IPA and report remaining physical-device testing.

### Acceptance checklist

- [ ] Existing design, theme/skin/font customizations, app icons and appearance preferences remain unchanged.
- [ ] First-time user can identify the next useful action without external instructions.
- [ ] Guidance can be dismissed and restored, survives relaunch as intended, and never modifies actual saves, accounts or queue.
- [ ] Experienced users can use every previous shortcut without completing onboarding.
- [ ] Connected, disconnected, discovery/approval-pending and unavailable states remain truthful; refreshes do not pop navigation.
- [ ] Import-only, remote/local processing and direct upload paths remain usable where supported.
- [ ] Selecting an operation routes to existing review/validation; it never silently submits work or marks it successful.
- [ ] Original saves and processed outputs remain protected, and no duplicate generation or unintended network calls occur.
- [ ] Known remote jobs, uncertain acceptance, rate-limited status, interrupted/cancelled work, unavailable network and confirmed failure retain existing recovery guarantees.
- [ ] Tests cover dismissed/visible state, launch with preexisting data, relaunch, disconnect mid-flow, app backgrounding, skipped optional operations and completion only on verified outcomes.
- [ ] All five localizations, privacy mode, dark/light/system appearance, all skins, Dynamic Type, VoiceOver, sufficient contrast, 44-point touch targets, iPhone and iPad rotation/split view are tested.
- [ ] Existing native navigation stacks remain stable across queue and discovery refreshes; back gestures and repeated page opening work.
- [ ] Existing automated tests and localization audit pass; native build, signing, bundle metadata and exact IPA verification are documented; distinguish simulator from actual console test results.

## 7. Copy/paste prompt to activate this work later

Copy everything inside the following block into a new development conversation when ready. The file alone is a backlog specification, not an instruction to begin implementation.

```text
# GarlicTransfer iOS — Guided usability refinement

Act as my GarlicTransfer iOS developer, SwiftUI engineer, GitHub maintainer,
and QA assistant.

Repository: https://github.com/jxzvyy/GarlicTransfer-iOS
Upstream: https://github.com/earthonion/GarlicTransfer
Target branch: developer only.

Read the latest live developer branch, AGENTS.md, .github/MAINTAINER_GUIDE.md
and .github/GUIDED_WORKFLOW_UX.md before changing anything. Use the actual
current source as the authority; the documented prototype is a visual and
interaction reference only.

I previously approved the guided workflow concept but never installed it
in our app. I now want you to implement it. Do not redesign the app.
I like our existing design; users are just getting confused.

Implement the optional compact Getting started guidance: connect the PS5,
download saves, manage saves and upload. Provide a tappable help action,
a persistent dismiss/restore preference, accurate next-step hints and
progress derived from verified real workflow states. Do not force users
through an onboarding sequence. Keep all direct and alternative workflows
available. Add concise context-specific explanations for Decrypt, Encrypt,
Resign and ReRegion, clarify existing empty/error/queue states, and use
the existing navigation and workflows rather than creating duplicates.
Keep all existing colors, skins, themes, fonts, visual design and features.

Use the complete reference SwiftUI code in the document as an interaction
guide, not as a drop-in production screen. Replace simulated behavior with
the real model and existing action/review routing; use existing theme
resolution, localization and accessibility conventions. Never report
success because a user taps a button. Do not mark skipped operations as
complete. Do not alter save integrity, credentials, queue recovery,
pairing, security, storage, upstream protocols, batching or network retry
policy. Do not add new dependencies unnecessarily. Preserve iPhone/iPad
support, privacy mode, existing settings, five languages, ad-hoc signing,
the in-app updater, direct IPA downloads and app icons. Do not reintroduce
Ed25519 signing. Keep the current application version.

Inspect before editing, identify regression risks, implement the minimal
changes, update applicable automated tests, verify all acceptance criteria
in the document, run localization and native build checks, and review the
full diff. Commit and push to developer only; trigger and monitor GitHub
Actions, fix failures caused by the patch, and verify the exact resulting
IPA. Never merge into main or release-candidate, publish a public release,
or tag without my explicit approval.

Report what changed, commit SHA, version/build, Actions link, verified build
status, direct IPA artifact link, and any limitations or physical-device
tests still needed. Do not claim tests or builds that were not verified.
```

## 8. Scope reminder

The approved design direction is recorded here for future maintainers. Implementation is deliberately deferred. No application feature, build behavior or public user-facing documentation changes merely because this file exists.
