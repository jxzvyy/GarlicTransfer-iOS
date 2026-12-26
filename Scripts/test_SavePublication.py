"""App wiring checks complement the filesystem and checkpoint XCTest cases."""
import unittest
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "App"
MODEL = (APP / "GarlicTransferApp.swift").read_text()
LIBRARY = (APP / "PublicSaveLibrary.swift").read_text()


class SavePublicationTests(unittest.TestCase):
    def test_all_linked_files_checked_before_removal(self):
        delete = MODEL.split("func deleteLocalSaves(", 1)[1].split("let previous=items", 1)[0]
        passes = delete.split("for validateOnly in [true,false]", 1)[1]
        for call in ["deleteResult", "deleteDownload"]:
            line = next(line for line in passes.splitlines() if "publicLibrary." + call in line)
            self.assertIn("validateOnly:validateOnly", line)
        recorded = LIBRARY.split("private func deleteRecorded(", 1)[1].split("private func matchingNames", 1)[0]
        self.assertLess(recorded.index("PublishedSave.verifyDownload"), recorded.index("removePublished("))
        self.assertIn("if !validateOnly", recorded)
        self.assertIn('kind:"download",category:"Downloads",directory:false,validateOnly:validateOnly,original:source', LIBRARY)

    def test_export_is_staged_before_visibility(self):
        export = LIBRARY.split("func writeWorkspaceExport(", 1)[1].split("func workspaceArchive", 1)[0]
        self.assertLess(export.index("copyProtected(source,to:temp)"), export.index("moveItem(at:temp,to:target)"))
        self.assertIn("defer{try? fm.removeItem(at:temp)}", export)

    def test_restore_validates_before_cleanup(self):
        restore = MODEL.split("let restored=try QueueSubmissionCheckpoint.restore(", 1)[1]
        self.assertLess(restore.index("items=restored.items"), restore.index("QueueResultCommit.removeUnreferenced"))

    def test_export_copy_matches_classic_zip_ceiling(self):
        self.assertIn("The ZIP must be smaller than 4 GiB.", MODEL)
        self.assertNotIn("Limit 1 GiB.", MODEL)
        snapshot = (APP / "SaveImportSnapshot.swift").read_text()
        self.assertIn("within the 11 GB remote limit.", snapshot)
        for strings in (APP / "Resources").glob("*.lproj/Localizable.strings"):
            with self.subTest(language=strings.parent.name):
                self.assertNotIn("Limit 1 GiB.", strings.read_text())
