"""Automated tests for the design-craft multi-harness plugin."""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CLI = REPO_ROOT / "bin" / "design-craft"

AGY_ALLOWED_KEYS = {
    "name",
    "displayName",
    "version",
    "description",
    "logo",
    "author",
    "homepage",
    "repository",
    "suggestedPrompts",
}

EXPECTED_COMPONENTS = (
    "design-taste",
    "web-guidelines",
    "anti-slop",
    "motion-craft",
    "design-systems",
    "apple-hig",
    "material-layouts",
    "visual-storytelling",
    "a11y-debugging",
    "generative-media",
)


class TestManifestsAndStructure(unittest.TestCase):
    def test_agy_plugin_json_strict_keys(self) -> None:
        data = json.loads((REPO_ROOT / "plugin.json").read_text(encoding="utf-8"))
        self.assertIsInstance(data, dict)
        unknown = set(data.keys()) - AGY_ALLOWED_KEYS
        self.assertEqual(unknown, set(), f"Unexpected keys in root plugin.json: {unknown}")
        self.assertEqual(data.get("name"), "design-craft")
        self.assertTrue(data.get("version"))
        self.assertTrue(data.get("logo"))
        self.assertTrue((REPO_ROOT / data["logo"]).is_file(), "logo asset missing")

    def test_claude_plugin_json(self) -> None:
        data = json.loads((REPO_ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(data.get("name"), "design-craft")
        self.assertEqual(data.get("skills"), "./skills")
        mp = json.loads((REPO_ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(mp.get("name"), "design-craft")
        self.assertTrue(any(p.get("name") == "design-craft" for p in mp.get("plugins", [])))

    def test_codex_plugin_json(self) -> None:
        data = json.loads((REPO_ROOT / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(data.get("name"), "design-craft")
        self.assertEqual(data.get("skills"), "./skills")

    def test_pi_package_json(self) -> None:
        data = json.loads((REPO_ROOT / "package.json").read_text(encoding="utf-8"))
        self.assertEqual(data.get("name"), "design-craft")
        self.assertEqual(data.get("pi", {}).get("skills"), ["./skills"])

    def test_rules_agents_md_line_limit(self) -> None:
        agents_md = REPO_ROOT / "rules" / "AGENTS.md"
        self.assertTrue(agents_md.is_file())
        lines = agents_md.read_text(encoding="utf-8").splitlines()
        self.assertLessEqual(len(lines), 25, f"rules/AGENTS.md has {len(lines)} lines (>25)")

    def test_components_and_skill_symlinks(self) -> None:
        for comp in EXPECTED_COMPONENTS:
            skill_md = REPO_ROOT / "components" / comp / "SKILL.md"
            self.assertTrue(skill_md.is_file(), f"Missing {skill_md}")
            text = skill_md.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n"), f"{skill_md} missing YAML frontmatter")
            self.assertIn(f"name: {comp}", text, f"{skill_md} name mismatch")
            self.assertIn("description:", text, f"{skill_md} missing description")
            refs_dir = REPO_ROOT / "components" / comp / "references"
            self.assertTrue(refs_dir.is_dir(), f"Missing {refs_dir}")
            link = REPO_ROOT / "skills" / comp
            self.assertTrue(link.is_symlink(), f"Missing symlink {link}")
            self.assertEqual(os.readlink(link), f"../components/{comp}")

    def test_upstream_registry_and_lock(self) -> None:
        upstream = json.loads((REPO_ROOT / "upstream.json").read_text(encoding="utf-8"))
        sources = upstream.get("sources", [])
        self.assertEqual(len(sources), 23, f"Expected 23 upstream sources, got {len(sources)}")
        valid_kinds = {"git", "web-doc", "xcode-doc"}
        seen_ids: set[str] = set()
        for src in sources:
            for field in ("id", "component", "kind", "url", "paths", "license", "enabled"):
                self.assertIn(field, src, f"Missing '{field}' in upstream source {src}")
            self.assertIn(src["kind"], valid_kinds)
            self.assertIn(src["component"], EXPECTED_COMPONENTS)
            self.assertNotIn(src["id"], seen_ids)
            seen_ids.add(src["id"])

        lock = json.loads((REPO_ROOT / "UPSTREAM_LOCK.json").read_text(encoding="utf-8"))
        locked = lock.get("sources", {})
        self.assertEqual(set(locked.keys()), seen_ids, "UPSTREAM_LOCK.json must match upstream.json IDs")
        for sid, entry in locked.items():
            self.assertTrue(entry.get("synced_at"), f"Missing synced_at for {sid}")
            if entry.get("kind") == "git":
                self.assertRegex(entry.get("sha", ""), r"^[0-9a-f]{40}$")
            else:
                self.assertRegex(entry.get("content_sha256", ""), r"^[0-9a-f]{64}$")

        notices = (REPO_ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
        self.assertGreater(len(notices), 200)


class TestCLI(unittest.TestCase):
    def test_list_json(self) -> None:
        res = subprocess.run([str(CLI), "list", "--json"], text=True, capture_output=True, check=True)
        payload = json.loads(res.stdout)
        names = [c["component"] for c in payload["components"]]
        self.assertEqual(names, list(EXPECTED_COMPONENTS))

    def test_enable_disable_idempotency_in_sandbox(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            clone = Path(tmp) / "design-craft"
            shutil.copytree(REPO_ROOT, clone, symlinks=True, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            sandbox_cli = clone / "bin" / "design-craft"
            target = "visual-storytelling"
            link = clone / "skills" / target

            # Disable twice (idempotent)
            subprocess.run([str(sandbox_cli), "disable", target], check=True, capture_output=True)
            self.assertFalse(link.exists() or link.is_symlink())
            subprocess.run([str(sandbox_cli), "disable", target], check=True, capture_output=True)
            cfg = json.loads((clone / "config.local.json").read_text(encoding="utf-8"))
            self.assertIn(target, cfg["disabled"])

            # Enable twice (idempotent)
            subprocess.run([str(sandbox_cli), "enable", target], check=True, capture_output=True)
            self.assertTrue(link.is_symlink())
            self.assertEqual(os.readlink(link), f"../components/{target}")
            subprocess.run([str(sandbox_cli), "enable", target], check=True, capture_output=True)
            cfg = json.loads((clone / "config.local.json").read_text(encoding="utf-8"))
            self.assertNotIn(target, cfg["disabled"])

    def test_install_pi_and_agy_in_sandbox(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            agy_dir = tmp_path / "agy-plugins"
            pi_settings = tmp_path / "settings.json"
            pi_settings.write_text(
                json.dumps({"packages": ["/existing/pkg"], "defaultModel": "auto"}, indent=2) + "\n",
                encoding="utf-8",
            )
            env = os.environ.copy()
            env["AGY_PLUGINS_DIR"] = str(agy_dir)
            env["PI_SETTINGS_PATH"] = str(pi_settings)
            subprocess.run([str(CLI), "install", "--harnesses", "agy,pi"], env=env, check=True, capture_output=True)
            subprocess.run([str(CLI), "install", "--harnesses", "agy,pi"], env=env, check=True, capture_output=True)

            self.assertTrue((agy_dir / "design-craft").is_symlink())
            self.assertEqual((agy_dir / "design-craft").resolve(), REPO_ROOT.resolve())

            updated = json.loads(pi_settings.read_text(encoding="utf-8"))
            self.assertEqual(updated["defaultModel"], "auto")
            self.assertEqual(updated["packages"], ["/existing/pkg", str(REPO_ROOT)])

    def test_sync_check_git_drift_in_sandbox(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            clone = tmp_path / "design-craft"
            shutil.copytree(REPO_ROOT, clone, symlinks=True, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            cache = tmp_path / "cache"
            fake_repo = cache / "fake-src"
            fake_repo.mkdir(parents=True)
            subprocess.run(["git", "init", "-q"], cwd=fake_repo, check=True)
            subprocess.run(["git", "config", "user.name", "Test"], cwd=fake_repo, check=True)
            subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=fake_repo, check=True)
            (fake_repo / "README.md").write_text("hello\n", encoding="utf-8")
            subprocess.run(["git", "add", "README.md"], cwd=fake_repo, check=True)
            subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=fake_repo, check=True)
            sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=fake_repo, text=True, capture_output=True, check=True).stdout.strip()

            (clone / "upstream.json").write_text(
                json.dumps(
                    {
                        "sources": [
                            {
                                "id": "fake-src",
                                "component": "design-taste",
                                "kind": "git",
                                "url": "https://example.com/fake-src.git",
                                "paths": ["README.md"],
                                "license": "MIT",
                                "enabled": True,
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            (clone / "UPSTREAM_LOCK.json").write_text(
                json.dumps(
                    {
                        "schema_version": 1,
                        "sources": {
                            "fake-src": {
                                "kind": "git",
                                "component": "design-taste",
                                "url": "https://example.com/fake-src.git",
                                "sha": sha,
                                "synced_at": "2026-01-01T00:00:00Z",
                            }
                        },
                    }
                ),
                encoding="utf-8",
            )
            env = os.environ.copy()
            env["DESIGN_CRAFT_CACHE_DIR"] = str(cache)
            ok = subprocess.run([str(clone / "bin" / "design-craft"), "sync", "--check"], env=env, capture_output=True)
            self.assertEqual(ok.returncode, 0)

            (fake_repo / "README.md").write_text("changed\n", encoding="utf-8")
            subprocess.run(["git", "add", "README.md"], cwd=fake_repo, check=True)
            subprocess.run(["git", "commit", "-q", "-m", "drift"], cwd=fake_repo, check=True)
            drift = subprocess.run([str(clone / "bin" / "design-craft"), "sync", "--check"], env=env, capture_output=True)
            self.assertNotEqual(drift.returncode, 0)


class TestHygieneAndPrivacy(unittest.TestCase):
    FORBIDDEN_PATTERNS = [
        (r"Co-Authored-By:", "AI co-author trailer"),
        (r"Generated with (?:Claude|Codex|ChatGPT|Antigravity|Gemini)", "AI attribution"),
        (r"/Users/principalwater", "Hardcoded home directory path"),
        (r"\b192\.168\.\d+\.\d+\b", "Private LAN IP"),
        (r"\b100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d+\.\d+\b", "Tailscale/CGNAT IP"),
        (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "Private key"),
        (r"\b(?:sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,})\b", "API token"),
        (r"[A-Za-z0-9._%+-]+@(?:yahoo|gmail|icloud|proton)\.com", "Personal email"),
    ]

    def test_no_pii_secrets_or_ai_attribution(self) -> None:
        skip_dirs = {".git", "__pycache__"}
        for path in REPO_ROOT.rglob("*"):
            if not path.is_file():
                continue
            if any(part in skip_dirs for part in path.parts):
                continue
            if path.name == "config.local.json" or path.resolve() == Path(__file__).resolve():
                continue
            if path.is_symlink():
                continue
            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            rel = path.relative_to(REPO_ROOT)
            for pattern, label in self.FORBIDDEN_PATTERNS:
                self.assertIsNone(
                    re.search(pattern, content, re.IGNORECASE),
                    f"Forbidden {label} found in {rel}",
                )


if __name__ == "__main__":
    unittest.main()
