"""Tests for the manifests that let each AI tool load this repository.

Every tool reads the same `skills/` directory through its own small manifest.
These tests read the real repository on purpose: the release version lives in
eight files, and a mismatch between them is a release-blocking defect.
"""
import json
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

JSON_MANIFESTS = (
    "npx/package.json",
    ".claude-plugin/plugin.json",
    ".codex-plugin/plugin.json",
    ".antigravity-plugin/plugin.json",
    "gemini-extension.json",
)
PLUGIN_MANIFESTS = JSON_MANIFESTS[1:]


def load(path):
    return json.loads((REPO_ROOT / path).read_text(encoding="utf-8"))


def release_versions():
    versions = {path: load(path).get("version") for path in JSON_MANIFESTS}
    for path in ("README.md", "npx/README.md"):
        text = (REPO_ROOT / path).read_text(encoding="utf-8")
        match = re.search(r"^Version: (\S+)$", text, re.M)
        versions[path] = match.group(1) if match else None
    changelog = (REPO_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    match = re.search(r"^## \[(\d[^\]]*)\]", changelog, re.M)
    versions["CHANGELOG.md"] = match.group(1) if match else None
    return versions


class HostManifestTests(unittest.TestCase):
    def test_release_version_is_the_same_in_all_eight_files(self):
        versions = release_versions()
        self.assertEqual(len(versions), 8)
        self.assertNotIn(None, versions.values(), versions)
        self.assertEqual(len(set(versions.values())), 1, versions)

    def test_every_manifest_uses_the_same_plugin_name(self):
        names = {path: load(path).get("name") for path in PLUGIN_MANIFESTS}
        self.assertEqual(set(names.values()), {"apple-agent-kit"}, names)

    def test_gemini_extension_adds_no_always_on_context(self):
        # Without contextFileName, Gemini CLI loads a root GEMINI.md if there is
        # one. Either would put text in every session of every user.
        self.assertNotIn("contextFileName", load("gemini-extension.json"))
        self.assertFalse((REPO_ROOT / "GEMINI.md").exists())


if __name__ == "__main__":
    unittest.main()
