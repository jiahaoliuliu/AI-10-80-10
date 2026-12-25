"""Offline smoke tests for the workspace commands documented in SKILL.md."""
from pathlib import Path
import os
import subprocess
import tempfile
import unittest


class Workspace(unittest.TestCase):
    def git(self, *args, cwd=None):
        return subprocess.check_output(
            ["git", *args], cwd=cwd or self.repo, env=self.env, text=True
        ).strip()

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name).resolve()
        self.repo = root / "demo"
        self.repo.mkdir()
        self.worktree = root / "DEMO-42-preserve-search-filters"
        self.branch = "DEMO-42/preserve-search-filters"
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                        GIT_ALLOW_PROTOCOL="file")
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        self.git("commit", "-qm", "base", "--allow-empty")
        remote = root / "source.git"
        self.git("clone", "-q", "--bare", str(self.repo), str(remote))
        self.git("remote", "add", "origin", str(remote))
        self.git("fetch", "-q", "origin")
        self.git("remote", "set-head", "origin", "main")

    def exercise(self, source, separate):
        skill = (Path(__file__).resolve().parents[1] / "SKILL.md").read_text()
        target = self.worktree if separate else self.repo
        base = "origin/main"
        if source == "local":
            self.branch = "DEMO-42-previous-title"
        upstream = "origin/" + self.branch
        expected = self.git("rev-parse", base)
        if source != "new":
            expected = self.git("commit-tree", "HEAD^{tree}", "-p", "HEAD", "-m", "task")
            if source == "local":
                self.git("branch", self.branch, expected)
            else:
                self.git("update-ref", "refs/remotes/" + upstream, expected)
        if separate:
            (self.repo / "keep.txt").write_text("preserve")
            cmd = ["worktree", "add"]
        else:
            cmd = ["switch"]
        if source != "local":
            cmd += ["--track" if source == "remote" else "--no-track",
                    "-b" if separate else "-c", self.branch]
        if separate:
            cmd.append(str(target))
        cmd.append({"local": self.branch, "remote": upstream, "new": base}[source])
        # Ensure the tested command matches the published example without
        # ever executing text read from a Markdown file.
        variables = {str(target): '"$dir"', self.branch: '"$branch"',
                     base: '"$base"', upstream: '"$remote/$branch"'}
        self.assertIn("`git " + " ".join(variables.get(a, a) for a in cmd) + "`", skill)
        self.git(*cmd)
        self.assertEqual(self.git("branch", "--show-current", cwd=target), self.branch)
        self.assertEqual(self.git("rev-parse", "HEAD", cwd=target), expected)
        self.assertEqual(Path(self.git("rev-parse", "--show-toplevel", cwd=target)).resolve(), target)
        self.assertEqual(self.git("worktree", "list", "--porcelain").count("worktree "), 1 + separate)
        if separate:
            self.assertEqual((self.repo / "keep.txt").read_text(), "preserve")
            self.assertEqual(self.git("branch", "--show-current"), "main")
        if source == "remote":
            self.assertEqual(self.git("rev-parse", "--abbrev-ref", "@{u}", cwd=target), upstream)

    def test_new_worktree(self):
        self.exercise("new", True)

    def test_new_branch(self):
        self.exercise("new", False)

    def test_local_worktree(self):
        self.exercise("local", True)

    def test_local_branch(self):
        self.exercise("local", False)

    def test_remote_worktree(self):
        self.exercise("remote", True)

    def test_remote_branch(self):
        self.exercise("remote", False)


if __name__ == "__main__":
    unittest.main()
