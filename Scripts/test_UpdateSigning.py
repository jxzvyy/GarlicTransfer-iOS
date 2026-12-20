import os
import unittest
from unittest.mock import patch

import PublishingPromotion
from UpdateSigning import metadata

MANIFEST = dict(repository="jxzvyy/GarlicTransfer-ios", tag="v0.4.30", version="0.4.30",
                build="530", source_run_id="42", source_sha="b" * 40,
                ipa="GarlicTransfer-iOS-0.4.30-b530.ipa", size=1024, sha256="a" * 64)


class PreparedUpdateTests(unittest.TestCase):
    def test_canonical_metadata_binds_exact_source_and_ipa(self):
        expected = ("garlictransfer-ios-update-v1\njxzvyy/GarlicTransfer-ios\n"
                    "dev.garlictransfer.ios\nv0.4.30\n0.4.30\n530\n42\n"
                    + "b" * 40 + "\nGarlicTransfer-iOS-0.4.30-b530.ipa\n1024\n"
                    + "a" * 64 + "\n")
        self.assertEqual(metadata(MANIFEST).decode("ascii"), expected)
        for field, changed in (("repository", "example/Other"), ("tag", "v0.4.30-beta.1"),
                               ("version", "0.4.31"), ("build", "531"),
                               ("source_run_id", "43"), ("source_sha", "c" * 40),
                               ("ipa", "different.ipa"), ("size", 1025),
                               ("sha256", "d" * 64)):
            with self.subTest(field=field):
                self.assertNotEqual(metadata(dict(MANIFEST, **{field: changed})), metadata(MANIFEST))
        with self.assertRaises(ValueError):
            metadata(dict(MANIFEST, tag="v0.4.30\ninjected"))

    def test_public_release_rejects_missing_owner_approval_before_writes(self):
        for gate, confirmation in (("false", "PUBLISH " + MANIFEST["sha256"]),
                                   ("true", "PUBLISH " + "0" * 64)):
            env = {"GITHUB_REPOSITORY": MANIFEST["repository"], "PREPARED_RUN": "42",
                   "PROMOTION_MODE": "live", "GITHUB_REF": "refs/heads/main",
                   "PROMOTION_ENABLED": gate, "GITHUB_SHA": "e" * 40,
                   "PROMOTION_CONFIRMATION": confirmation}
            with patch.dict(os.environ, env, clear=True), \
                 patch.object(PublishingPromotion, "load_prepared",
                              return_value=(MANIFEST, {MANIFEST["ipa"]: (b"IPA", None)}, "", "")), \
                 patch.object(PublishingPromotion, "GitHubRelease") as transport:
                with self.assertRaisesRegex(ValueError, "locked|confirmation"):
                    PublishingPromotion.main()
                transport.assert_not_called()


if __name__ == "__main__":
    unittest.main()
