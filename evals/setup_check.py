"""No model calls, credentials, network or writes outside a temporary workspace."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SETUP = ROOT / "scripts/setup.py"


class SetupTests(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.project = Path(self.scratch.name) / "Team č sandbox"
        self.project.mkdir()

    def invoke(self, *args, fail=False):
        run = subprocess.run([sys.executable, str(SETUP), "--project", str(self.project), *args],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode != 0, fail, run.stderr or run.stdout)
        return run.stderr if fail else run.stdout

    def snapshot(self):
        return {p.relative_to(self.project): p.read_bytes()
                for p in self.project.rglob("*") if p.is_file()}

    def test_clean(self):
        self.invoke("--dry-run")
        self.invoke("--check", fail=True)
        self.assertEqual(self.snapshot(), {})
        self.invoke()
        self.invoke("--check")
        docs = list((ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(docs), 14)
        for doc in docs:
            for host in [".agents", ".claude"]:
                installed = self.project / host / doc.relative_to(ROOT)
                self.assertEqual(installed.read_bytes(), doc.read_bytes())
                self.assertFalse(installed.is_symlink())
        self.assertIn("Changed 0 files", self.invoke())
        self.invoke("--remove")
        self.assertEqual(self.snapshot(), {})

    def test_preserve_team_rules(self):
        guide = self.project / "AGENTS.md"
        guide.write_bytes(b"Team rules\r\nSecond line")
        (self.project / "CLAUDE.md").write_text("Local policy")
        self.invoke()
        self.assertEqual(guide.read_bytes().count(b"<!-- speedx:start -->"), 1)
        guide.write_bytes(guide.read_bytes() + b"\nNew team note")
        self.invoke("--check")
        self.invoke("--remove")
        self.assertEqual(guide.read_bytes(), b"Team rules\r\nSecond line\nNew team note")
        self.assertEqual((self.project / "CLAUDE.md").read_text(), "Local policy")

    def test_existing_directories_and_map_survive(self):
        team = self.project / ".claude/skills"
        team.mkdir(parents=True)
        self.invoke()
        saved = self.project / ".speedx/services.md"
        saved.write_text("Team map")
        self.invoke("--remove")
        self.assertTrue(team.is_dir())
        self.assertEqual(saved.read_text(), "Team map")

    def test_collision(self):
        other = self.project / ".claude/skills/zm/SKILL.md"
        other.parent.mkdir(parents=True)
        other.write_text("Different skill")
        before = self.snapshot()
        self.invoke(fail=True)
        self.assertEqual(self.snapshot(), before)

    def test_modified_install(self):
        self.invoke()
        (self.project / ".agents/skills/ticket/SKILL.md").write_text("Personal edits")
        before = self.snapshot()
        for args in [[], ["--remove"], ["--check"]]:
            self.invoke(*args, fail=True)
            self.assertEqual(self.snapshot(), before)

    def test_link(self):
        outside = self.project.parent / "other"
        outside.mkdir()
        try:
            (self.project / ".claude").symlink_to(outside, target_is_directory=True)
        except OSError:
            self.skipTest("Cannot create a directory link here")
        self.invoke(fail=True)
        self.assertFalse(list(outside.iterdir()))

    def test_override(self):
        (self.project / "AGENTS.override.md").write_text("Team overrides")
        self.invoke(fail=True)
        self.assertFalse((self.project / ".agents").exists())

    def test_locator(self):
        subprocess.run(["git", "init", "-q"], cwd=self.project, check=True)
        for folder in ("payments", "payments/vendor", "other"):
            (self.project / folder).mkdir()
            (self.project / folder / "api.py").write_text("# route\npost('/foo.bar') # PRIVATE_DATA\n")
        (self.project / "payments/pyproject.toml").touch()
        (self.project / "other/near.py").write_text("post('/fooXbar')\n")
        subprocess.run(["git", "add", "."], cwd=self.project, check=True)
        out = subprocess.check_output([sys.executable, str(ROOT / "skills/ticket/scripts/locate.py"),
                                       "--", "/foo.bar"], cwd=self.project, text=True)
        self.assertIn("payments/api.py:2  module=payments", out)
        self.assertNotIn("vendor", out)
        self.assertNotIn("near.py", out)
        self.assertNotIn("PRIVATE_DATA", out)

    def test_startup_budget(self):
        defaults = (ROOT / "defaults/always-on.md").read_bytes()
        docs = list((ROOT / "skills").glob("*/SKILL.md"))
        desc = [line for d in docs for line in d.read_bytes().splitlines()
                if line.startswith(b"description:")]
        self.assertEqual(len(desc), len(docs))
        # Text budget only. Hosts use different wrappers and tokenizers.
        self.assertLess(len(defaults), 1100)
        self.assertLess(sum(map(len, desc)), 1300)
        self.assertNotIn(b"@.agents/skills", defaults)


if __name__ == "__main__":
    unittest.main()
