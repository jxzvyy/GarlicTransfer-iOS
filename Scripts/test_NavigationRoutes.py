"""Source-level regression guards for the native navigation hierarchy.

These protect the production route wiring in the regular CI job. They do not
replace an iPhone/iPad runtime test of SwiftUI navigation during model updates.
"""
import re
import unittest
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "App"
ROOT = (APP / "GarlicTransferApp.swift").read_text()
CONTENT = ROOT.split("private struct ContentView: View", 1)[1].split(
    "private struct AccountDraft:", 1
)[0]


class NavigationRoutesTests(unittest.TestCase):
    def test_all_four_tabs_use_independent_modern_stacks(self):
        tabs = CONTENT.split("private var tabRoot:some View", 1)[1].split(
            "var body: some View", 1
        )[0]
        self.assertEqual(len(re.findall(r"NavigationStack\b", tabs)), 4)
        for name in ("home", "saves", "activity", "settings"):
            self.assertEqual(tabs.count(f".tag(MobileTab.{name})"), 1)
        for path, page in (("settings", "SettingsPage"), ("activity", "ActivityPage")):
            self.assertIn(f"@State private var {path}Path:[{page}]=[]", CONTENT)
            self.assertIn(f"NavigationStack(path:${path}Path)", tabs)
            self.assertIn(f".navigationDestination(for:{page}.self)", tabs)
        self.assertNotIn("NavigationView", tabs)

    def test_settings_and_nested_credits_use_same_registered_route(self):
        for page, target in (("support", "supportProjectSettings"), ("credits", "creditsSettings")):
            self.assertIn(f"NavigationLink(value:SettingsPage.{page})", CONTENT)
            self.assertIn(f"case .{page}: return AnyView({target})", CONTENT)
        self.assertIn("settingsDestination(page)", CONTENT)
        self.assertNotRegex(CONTENT, r"NavigationLink\s*\{\s*settingsDestination")

    def test_all_settings_route_links_have_registered_destinations(self):
        files = ["GarlicTransferApp.swift", "VolunteerWorkerSettingsView.swift",
                 "NetworkDiagnosticsView.swift", "LocalJBWorkerSettingsView.swift",
                 "TesterDiagnosticsView.swift", "WorkflowUtilities.swift"]
        sources = "\n".join((APP / name).read_text() for name in files)
        # The first trailing closure has no label in Swift.
        self.assertNotRegex(sources, r"NavigationLink\(value:[^\n]+?\)\s+label:\s*\{")
        linked = set(re.findall(r"value:SettingsPage\.(\w+)", sources))
        destinations = CONTENT.split("private func settingsDestination(", 1)[1].split(
            "@State private var oracleMessage", 1
        )[0]
        registered = set(re.findall(r"case \.(\w+)", destinations))
        self.assertEqual(linked, registered)
        # The regression also affected nested pages in other source files.
        self.assertTrue({"volunteerConfiguration", "localTesterDiagnostics",
                         "reportPreview", "fontLicense", "uploadHistory"} <= registered)

    def test_background_refresh_does_not_write_navigation_path(self):
        # Explicit settings jumps may replace the path. Back gestures and
        # value links write through the stack binding, not refresh callbacks.
        assignments = re.findall(r"(?m)^\s*(settingsPath|activityPath)\s*=.*$", CONTENT)
        self.assertEqual(assignments, ["settingsPath"])
        self.assertRegex(CONTENT, r"private func openSettings\(_ page:SettingsPage\)\s*\{\s*settingsPath=\[page\]\s*tab = \.settings")
        self.assertIn('NavigationLink("View full activity log",value:ActivityPage.log)', CONTENT)

    def test_modal_flows_do_not_use_legacy_navigation_view(self):
        for path in APP.glob("*.swift"):
            self.assertNotRegex(path.read_text(), r"\bNavigationView\s*\{", path.name)


if __name__ == "__main__":
    unittest.main()
