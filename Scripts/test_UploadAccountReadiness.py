"""Guard native review integration; hardware validation remains separate."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVIEW = (ROOT / "App/RegionView.swift").read_text().split("struct UploadReviewView:View", 1)[1].split("struct EncryptedUploadImportView", 1)[0]
MODEL = (ROOT / "App/GarlicTransferApp.swift").read_text()
LIBRARY = (ROOT / "App/UploadLibrary.swift").read_text()

class UploadAccountReadinessTests(unittest.TestCase):
    def test_processed_gate_and_original_bypass(self):
        self.assertIn("restoringOriginals ? !overrideMismatch : accountReady", REVIEW)
        self.assertIn(".disabled(!readyDestination)", REVIEW)
        self.assertIn("guard readyDestination", REVIEW)
        self.assertIn("check.key==key && check.error==nil", REVIEW)

    def test_refresh_and_selection_invalidate_result(self):
        self.assertIn("selection:selected,revision:accountRevision", REVIEW)
        self.assertIn("let host=model.selectedConsole?.info.hostID", REVIEW)
        self.assertIn("!showMetadataBrowse", REVIEW)
        self.assertIn("accountRevision=UUID()", REVIEW.split(".sheet(isPresented:$showMetadataBrowse,onDismiss:{", 1)[1])
        self.assertIn(".task(id:accountCheckKey)", REVIEW)
        self.assertIn("guard !Task.isCancelled,accountCheckKey==key", REVIEW)

    def test_shared_account_resolver_and_final_validation(self):
        self.assertIn("ConsoleAccountIdentity.targetUploadAccount(selectedResults.map", REVIEW)
        self.assertIn("ConsoleAccountIdentity.targetUploadAccount(external.map", MODEL)
        self.assertIn("UploadLibrary.validateDestinationAccount(account,context:context,root:root)", MODEL)
        self.assertIn("_=try externalUser(account,context:context,stage:stage)", LIBRARY)
        self.assertIn("let user=try externalUser(first.account,context:context,stage:stage)", LIBRARY)
        self.assertIn("ConsoleAccountIdentity.uniqueUploadUser(account,rows:rows)", LIBRARY)

if __name__ == "__main__":
    unittest.main()
