"""public_check: what must not leave with this repository. Every name and address here is made up. Run: python tools/test_public_check.py"""
import os, subprocess, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
AT = "@"          # so that this file itself holds no address the check would stop
PRIVATE, WORK, SAFE = "zelda.q" + AT + "gmail.com", "zelda" + AT + "machau.in", "1+z" + AT + "users.noreply.github.com"


class Out(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.d = Path(t.name) / "r"
        self.d.mkdir()
        self.env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "MACHAU_PEOPLE": "Zelda Quill\nOm Tarn", "MACHAU_PEOPLE_DIR": str(self.d / "none"), "GIT_CONFIG_GLOBAL": os.devnull}
        self.git("init", "-q", "-b", "main")
        self.commit("start", {"a.md": "Hello from the team."})
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")

    def git(self, *a, mail=SAFE):
        who = ["-c", "user.name=team", "-c", "user.email=" + mail, "-c", "commit.gpgsign=false"]
        return subprocess.run(["git", *who, *a], cwd=self.d, env=self.env, check=True, capture_output=True, text=True).stdout

    def commit(self, text, files=None, mail=SAFE):
        for name, body in (files or {}).items():
            (self.d / name).write_text(body, encoding="utf-8")
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", text, mail=mail)

    def check(self, *a, **env):
        r = subprocess.run([sys.executable, str(HERE / "public_check.py"), *a], cwd=self.d, env={**self.env, **env}, capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    def test_clean_goes_out(self):
        self.commit("New rule\n\nCo-Authored-By: Claude <noreply" + AT + "anthropic.com>", {"b.md": "Write to test" + AT + "example.com, clone git" + AT + "github.com:x/y"})
        code, said = self.check()
        self.assertEqual(code, 0, said)
        self.assertIn("nothing about a person", said)

    def test_a_squashed_pull_request(self):
        self.commit("Better kit (#1)\n\nCo-authored-by: Someone <" + PRIVATE + ">")
        code, said = self.check()
        self.assertEqual(code, 1)
        self.assertRegex(said, r"text:\d+: a mail address")
        self.assertNotIn("zelda", said.lower(), "the message is public too")

    def test_the_address_a_commit_is_written_under(self):
        for mail in (PRIVATE, WORK, "me" + AT + "Someones-MacBook.local"):
            self.commit("fix", mail=mail)
            code, said = self.check("--range", "HEAD~1..HEAD")
            self.assertEqual(code, 1, mail)
            self.assertIn("noreply", said)
            self.assertNotIn(mail, said)

    def test_names_in_files_texts_and_file_names(self):
        for files, text in (({"b.md": "Ask ZELDA first."}, "x"), ({"b.md": "zelda-quill's list"}, "x"), ({}, "As Zelda wanted"), ({"for-zelda.md": "x"}, "x"), ({"b.ts": "// (Om Tarn, 28 Nov)"}, "x")):
            self.setUp()
            self.commit(text, files)
            code, said = self.check()
            self.assertEqual(code, 1, (files, text))
            self.assertIn("a name from the people list", said)
            self.assertNotIn("zelda", said.lower().replace("for-zelda.md", ""))
        self.setUp()
        self.commit("x", {"b.md": "Zeldas, grizelda and omen are other words."})
        self.assertEqual(self.check()[0], 0)

    def test_without_the_list_it_says_so(self):
        self.commit("As Zelda wanted")
        code, said = self.check(MACHAU_PEOPLE="")
        self.assertEqual(code, 0)
        self.assertIn("NAMES WERE NOT CHECKED", said)
        self.assertEqual(self.check("--names-needed", MACHAU_PEOPLE="")[0], 1)
        self.commit("x\n\nCo-authored-by: Z <" + PRIVATE + ">")
        self.assertEqual(self.check(MACHAU_PEOPLE="")[0], 1, "addresses need no list")

    def test_only_new_commits_count_unless_asked(self):
        self.commit("old, by Zelda")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.commit("new")
        self.assertEqual(self.check()[0], 0)
        self.assertEqual(self.check("--history")[0], 1)

    def test_a_branch_that_is_pushed(self):
        """The hook git runs before a push."""
        self.commit("x\n\nCo-authored-by: Z <" + PRIVATE + ">")
        (self.d / "tools").mkdir()
        (self.d / "tools/public_check.py").write_text((HERE / "public_check.py").read_text(encoding="utf-8"), encoding="utf-8")
        self.commit("tool")
        head, zero = self.git("rev-parse", "HEAD").strip(), "0" * 40
        if os.name == "nt":
            self.skipTest("git runs the hook with its own shell there")
        run = lambda line: subprocess.run(["sh", str(HERE / "hooks/pre-push"), "origin", "x"], input=line, cwd=self.d, env=self.env, capture_output=True, text=True)
        self.assertEqual(run("refs/heads/b %s refs/heads/b %s\n" % (head, zero)).returncode, 1)
        self.assertEqual(run("refs/heads/b %s refs/heads/b %s\n" % (head, self.git("rev-parse", "HEAD~1").strip())).returncode, 0, "only what is new there")
        self.assertEqual(run("(delete) %s refs/heads/b %s\n" % (zero, head)).returncode, 0)


class Workflows(unittest.TestCase):
    def test_nothing_from_outside_runs_with_our_rights(self):
        """What is in main reaches every colleague's computer: the tests may only read, and none runs with secrets for a pull request from a fork."""
        for f in (HERE.parent / ".github/workflows").glob("*.y*ml"):
            s = f.read_text(encoding="utf-8")
            self.assertNotRegex(s, r"pull_request_target|workflow_run", f.name)
            self.assertRegex(s, r"(?m)^permissions:\n  contents: read\n(?!  )", f.name)
            self.assertNotRegex(s, r"(?m)^ +permissions:|:\s*write\b", f.name)
            for uses in __import__("re").findall(r"uses:\s*(\S+)", s):
                self.assertTrue(uses.startswith("actions/"), uses)


if __name__ == "__main__":
    unittest.main()
