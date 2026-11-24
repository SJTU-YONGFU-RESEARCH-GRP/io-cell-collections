"""Classification and redistribution checks use synthetic manifests only."""
import json
from pathlib import Path
import tempfile
import unittest

from test_import_assets import models


class ClassificationTests(unittest.TestCase):
    def manifest(self, pdk_type="open_source", status="pending_review",
                 visibility="private", directory=None, role="aggregate"):
        category = "private-libraries" if pdk_type == "commercial" else "public-libraries"
        directory = directory or ((category + "/" if role == "aggregate" else "")
                                  + "test/tiny/platform_000000000001")
        return {"schema_version": "cell.assets.v1", "layout": "cell-platform-v1",
                "layout_role": role,
                "repository_visibility": visibility,
                "libraries": [{"id": "tiny", "process": "test", "pdk_type": pdk_type,
                               "library_license_status": status, "directory": directory,
                               "source_notice_paths": ["LICENSE"]}],
                "files": [{"library_id": "tiny", "path": directory + "/tiny.lib",
                           "upstream_path": "tiny.lib", "sha256": "0" * 64,
                           "size": 1, "mode": "0644"}]}

    def load(self, data):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "manifest.json"
            path.write_text(json.dumps(data))
            return models.load_manifest(path)

    def test_open_pdk_pending_library_keeps_open_pdk_category(self):
        result = self.load(self.manifest())
        self.assertEqual(result["libraries"][0]["pdk_type"], "open_source")

    def test_private_visibility_accepts_both_pdk_types(self):
        for pdk_type in ("commercial", "open_source"):
            with self.subTest(pdk_type=pdk_type):
                self.load(self.manifest(pdk_type, "redistributable_with_notices"))

    def test_pdk_type_must_match_directory(self):
        for pdk_type, category in (("commercial", "public-libraries"),
                                   ("open_source", "private-libraries")):
            with self.subTest(pdk_type=pdk_type), self.assertRaisesRegex(ValueError, "Out-of-scope"):
                self.load(self.manifest(pdk_type, "vendor_terms_apply",
                                        directory=category + "/test/tiny/platform_000000000001"))

    def test_pending_annotation_does_not_change_directory(self):
        for pdk_type in ("commercial", "open_source"):
            with self.subTest(pdk_type=pdk_type):
                pending = self.load(self.manifest(pdk_type))
                resolved = self.load(self.manifest(pdk_type, "redistributable_with_notices"))
                self.assertEqual(pending["libraries"][0]["directory"],
                                 resolved["libraries"][0]["directory"])
                category = "private-libraries" if pdk_type == "commercial" else "public-libraries"
                with self.assertRaisesRegex(ValueError, "Out-of-scope"):
                    self.load(self.manifest(pdk_type, directory=category + "/license-pending/test/tiny/platform_000000000001"))

    def test_public_redistribution_checks_library_permission_for_both_pdk_types(self):
        for pdk_type in ("commercial", "open_source"):
            for status in ("pending_review", "vendor_terms_apply"):
                with self.subTest(pdk_type=pdk_type, status=status):
                    with self.assertRaisesRegex(ValueError, "unresolved/restricted"):
                        self.load(self.manifest(pdk_type, status, "public"))

    def test_visibility_does_not_reclassify_a_commercial_pdk(self):
        data = self.manifest("commercial", "redistributable_with_notices", "public")
        self.assertEqual(self.load(data)["libraries"][0]["pdk_type"], "commercial")
        data["libraries"][0]["source_notice_paths"] = []
        with self.assertRaisesRegex(ValueError, "redistribution review missing"):
            self.load(data)

    def test_main_importer_cannot_write_collection_submodule(self):
        with self.assertRaisesRegex(ValueError, "Out-of-scope"):
            self.load(self.manifest(status="redistributable_with_notices",
                                    directory="public-libraries/collections/test/tiny/platform_000000000001"))

    def test_standalone_collection_uses_the_same_process_family_and_version(self):
        data = self.load(self.manifest(status="redistributable_with_notices",
                                       visibility="public", role="collection"))
        self.assertEqual(data["libraries"][0]["directory"], "test/tiny/platform_000000000001")
        with self.assertRaisesRegex(ValueError, "unresolved/restricted"):
            self.load(self.manifest(visibility="public", role="collection"))

    def test_current_layout_rejects_legacy_snapshot_names_and_noncanonical_process(self):
        for directory in ("public-libraries/test/tiny/snapshot_000000000001",
                          "public-libraries/test/tiny/platform_123",
                          "public-libraries/ihp-sg13g2/tiny/platform_000000000001"):
            with self.subTest(directory=directory), self.assertRaisesRegex(ValueError, "Out-of-scope"):
                self.load(self.manifest(directory=directory))


if __name__ == "__main__":
    unittest.main()
