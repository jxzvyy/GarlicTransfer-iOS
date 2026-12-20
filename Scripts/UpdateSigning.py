"""Canonical metadata for source- and SHA-256-bound public IPA releases."""

import re

from IPADistribution import BUNDLE, require

METADATA = "prepared-update.txt"


def metadata(manifest):
    fields = ("garlictransfer-ios-update-v1", manifest["repository"], BUNDLE, manifest["tag"],
              manifest["version"], manifest["build"], manifest["source_run_id"], manifest["source_sha"],
              manifest["ipa"], str(manifest["size"]), manifest["sha256"])
    require(all(re.fullmatch(r"[A-Za-z0-9_./-]+", field) for field in fields),
            "Invalid prepared update metadata")
    return ("\n".join(fields) + "\n").encode("ascii")
