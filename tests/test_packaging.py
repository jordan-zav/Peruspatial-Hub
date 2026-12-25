import zipfile
from pathlib import Path

from scripts.package_plugin import PLUGIN_FILES, build_archive, plugin_version


def test_archive_contains_runtime_parser_catalog_and_bilingual_docs(tmp_path):
    archive = build_archive(str(tmp_path), legacy_copy=False)
    assert archive.name == f"PeruSpatial_Hub_QGIS_v{plugin_version()}.zip"
    with zipfile.ZipFile(archive) as bundle:
        assert bundle.testzip() is None
        metadata = bundle.read("peruspatial_hub/metadata.txt")
        assert metadata == (Path(__file__).resolve().parents[1] / "metadata.txt").read_bytes()
        assert b"qgisMinimumVersion=3.34" in metadata.splitlines()
        assert b"qgisMaximumVersion=4.99" in metadata.splitlines()
        assert set(bundle.namelist()) == {f"peruspatial_hub/{path}" for path in PLUGIN_FILES}
        for path in ("peruspatial_hub_ogc.py", "peruspatial_hub_connections.py", "peruspatial_hub_network.py", "README.es.md", "docs/AUDIT_20261028.md"):
            assert bundle.read(f"peruspatial_hub/{path}")
        assert bundle.read("peruspatial_hub/docs/INVENTORY_AUDIT_20261028.md")
