import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import personal_coach as pc


class Pilot(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        self.root = self.home / "MBP/roles/coach"
        self.own = "personal-coach/people/seat-one.md"
        for name in (pc.BASE, self.own, "personal-coach/people/other.md", "library/topic/one.md",
                     "outbox/day.md", "personal-coach/draft.md", "staff.md"):
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(name)
        self.cfg = self.home / ".config/mbp-coach"
        self.cfg.mkdir(parents=True)
        self.account = "seat@machau.in"
        self.config = dict(person="seat-one", company_emails=[self.account], separate_company_profile=True)
        (self.cfg / "collector.json").write_text(json.dumps(self.config))
        (self.home / ".claude.json").write_text(json.dumps(dict(oauthAccount=dict(emailAddress=self.account))))
        self.data = dict(seat=pc.identity(self.home), files=pc.bundle(self.home, "seat-one"))

    def test_scope_and_refresh(self):
        self.assertEqual(set(self.data["files"]), {pc.BASE, self.own, "library/topic/one.md"})
        pc.install(self.data, self.home)
        target = self.cfg / "training"
        for name in self.data["files"]:
            self.assertFalse((target / name).stat().st_mode & 0o222)
        del self.data["files"]["library/topic/one.md"]
        pc.install(self.data, self.home)
        self.assertFalse((target / "library/topic/one.md").exists())

    @unittest.skipUnless(sys.platform == "darwin" and
                         (Path.home() / "os/scheduled/coach-sessions/coach_nightly.py").is_file(),
                         "requires the provisioning Mac's collector checkout")
    def test_installed_reader_to_nightly(self):
        sys.path.insert(0, str(Path.home() / "os/scheduled/coach-sessions"))
        self.addCleanup(sys.path.pop, 0)
        import coach_nightly as night
        pc.install(self.data, self.home)
        app = self.home / "Library/Application Support/mbp-coach"
        app.mkdir(parents=True)
        shutil.copy(night.cs.__file__, app)
        js = """
        import {readCoach} from './machau-mod/hooks/host.ts'
        import {coachTurn} from './machau-mod/hooks/lib.ts'
        import {execFileSync} from 'node:child_process'
        const run = async ([cmd,...args]) => execFileSync(cmd,args,{encoding:'utf8',cwd:process.env.HOME+'/MBP'})
        const notes = JSON.parse(await readCoach({process:{run}},'mac'))
        if (!notes[1].includes('seat-one')) throw Error('bad seat')
        console.log(coachTurn('Personal Coach: How can I check this listing?'))
        """
        q = subprocess.check_output(['node', '--input-type=module', '-e', js],
                                    cwd=Path(__file__).resolve().parents[1],
                                    env=dict(os.environ, HOME=str(self.home)), text=True).strip()
        cs = night.cs
        self.addCleanup(setattr, cs, "HOME", cs.HOME)
        cs.HOME = self.home
        sample = 'ghp_' + 'a' * 36
        row = dict(type='user', sessionId='synthetic', company='mbp', accountEmail=self.account,
                   cwd=str(self.home / 'MBP'), message=dict(content=q + ' ' + sample))
        raw = json.dumps(row) + '\n'
        self.assertTrue(cs.proven_session(raw.encode(), 'claude', self.account))
        self.assertFalse(cs.proven_session(json.dumps(dict(row, personal=True)).encode(), 'claude', self.account))
        clean, _ = cs.redact(cs.strip_results(raw))
        self.assertNotIn(sample, clean)
        self.assertIn('[mbp-coach:v1]', night.compact_session(clean, 'claude'))

    def test_installed_identity_required(self):
        self.assertEqual(self.data["seat"]["person"], "seat-one")
        for change in (dict(person="other"), dict(person="../other"), dict(separate_company_profile=False),
                       dict(company_emails=["other@machau.in"])):
            (self.cfg / "collector.json").write_text(json.dumps({**self.config, **change}))
            with self.assertRaises(ValueError):
                pc.install(self.data, self.home)
        self.assertFalse((self.cfg / "training").exists())

    def test_scope_on_both_ends(self):
        for name in ("library/../staff.md", "library/BIL/a.md", "library/personal/a.md", "library/a.txt",
                     "personal-coach/people/other.md", "library/x\\..\\a.md", "/tmp/a.md"):
            with self.assertRaises(ValueError):
                pc.install(dict(self.data, files={**self.data["files"], name: "bad"}), self.home)
        with self.assertRaises(ValueError):
            pc.bundle(self.home, "../other")
        os.link(self.root / "staff.md", self.root / "library/link.md")
        with self.assertRaises(ValueError):
            pc.bundle(self.home, "seat-one")

    @unittest.skipIf(os.name == "nt", "symlinks may require elevated rights")
    def test_no_linked_folders(self):
        (self.root / "library/more").symlink_to(self.root / "personal-coach/people")
        with self.assertRaises(ValueError):
            pc.bundle(self.home, "seat-one")


if __name__ == "__main__":
    unittest.main()
