import configparser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def metadata():
    parser = configparser.ConfigParser(interpolation=None)
    parser.read(ROOT / "metadata.txt", encoding="utf-8")
    return parser["general"]


def test_metadata_links_use_canonical_repository():
    general = metadata()
    assert general["repository"].rstrip("/").lower() == "https://github.com/jordan-zav/peruspatial-hub"
    assert general["tracker"].rstrip("/").lower().endswith("/peruspatial-hub/issues")


def test_dual_qgis_compatibility_metadata():
    general = metadata()
    assert general["version"] == "1.4.1"
    assert general["qgisMinimumVersion"] == "3.34"
    assert general["qgisMaximumVersion"] == "4.99"
    assert "supportsQt6" not in general
    assert general["changelog"].startswith(f"{general['version']} - ")


def test_documentation_uses_metadata_version():
    version = metadata()["version"]
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    for filename in ("README.md", "README.es.md"):
        readme = (ROOT / filename).read_text(encoding="utf-8")
        assert f"badge/source-{version}-" in readme
    assert f"## {version} " in changelog
