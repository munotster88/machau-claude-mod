#!/usr/bin/env python3
"""public_check: nothing about a person goes out with this repository, which anybody can read.

  python tools/public_check.py                     the files as they are now, and the commits that are not on origin/main yet
  python tools/public_check.py --range A..B        the files, and exactly these commits
  python tools/public_check.py --history           the files, and every commit there is

Stops (exit 1):
  - a mail address in a file, a commit's text ("Co-authored-by" too) or a commit's author, unless it is one of the harmless ones below.
    GitHub writes "Co-authored-by: <name> <address>" by itself when a pull request is squashed: with the address the commits carry. So the
    commits of a pull request are checked BEFORE it is merged.
  - a name from the company's people list. That list is private and never stands here. It is read from MACHAU_PEOPLE (one name per line; in
    GitHub a secret) or from the folder MACHAU_PEOPLE_DIR (default ~/MBP/people). Without it the names are NOT checked, and the check says so;
    --names-needed makes that an error.
What it finds is told by place only, never by the word itself: these messages are public too.
Python 3.9 or newer, nothing else."""
import argparse, os, re, subprocess, sys

MAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
FINE = re.compile(r"[^@]+@(?:[a-z0-9-]+\.)*example\.(?:com|org|net)|[^@]+@[^@]+\.(?:example|invalid|test)|git@github\.com|noreply@(?:github|anthropic)\.com|[^@]+@users\.noreply\.github\.com"
                  r"|(?:seat|other)@machau\.in", re.I)          # the last two stand for nobody: tools/test_personal_coach.py
# Places where a founder's name has to stand, and how often: the person a report is sent to, and the address of our own service.
NAMED = {"machau-mod/skills/report-problem/SKILL.md": 1, "machau-mod/hooks/lib.ts": 3}


def git(*a):
    r = subprocess.run(["git", *a], capture_output=True)
    if r.returncode:
        sys.exit("public_check: git %s failed: %s" % (a[0], r.stderr.decode("utf-8", "replace").strip()[:200]))
    return r.stdout.decode("utf-8", "replace")


def people():
    """The names to look for, as patterns; None when there is no list here."""
    rows = [x.strip() for x in os.environ.get("MACHAU_PEOPLE", "").splitlines()]
    home = os.environ.get("MACHAU_PEOPLE_DIR") or os.path.expanduser("~/MBP/people")
    if not any(rows) and os.path.isdir(home):
        for f in sorted(os.listdir(home)):
            if f.endswith(".md"):
                with open(os.path.join(home, f), encoding="utf-8") as fh:
                    s = fh.read(4000)
                title = re.search(r"^title:\s*(.+)$", s, re.M)
                if title and re.search(r"^type:\s*person\b", s, re.M) and re.search(r"^org:.*\bmbp", s, re.M):
                    rows.append(title.group(1).split("(")[0].strip())
                    other = re.search(r"^aliases:\s*\[(.*)\]", s, re.M)
                    rows += re.findall(r'"([^"]+)"', other.group(1)) if other else []
    words = {w.lower() for r in rows for w in re.findall(r"[^\W\d_]{4,}", r)[:1]} | {r.lower() for r in rows if len(r.split()) > 1}
    return [re.compile(r"(?<![^\W_])%s(?![^\W_])" % r"\s+".join(map(re.escape, w.split())), re.I) for w in sorted(words)] if words else None


def look(text, names, place, out, allowed=0):
    """Every line with a mail address or a name in it: "file:line: what"."""
    found = []
    for n, line in enumerate(text.splitlines(), 1):
        if any(not FINE.fullmatch(m) for m in MAIL.findall(line)):
            out.append("%s:%d: a mail address" % (place, n))
        if any(p.search(line) for p in names or ()):
            found.append("%s:%d: a name from the people list" % (place, n))
    if len(found) > allowed:
        out += found


def commits(rng):
    """[(short id, author and committer address, whole text)]"""
    raw = git("log", "--format=%h%x00%ae%n%ce%x00%an%n%cn%n%B%x01", rng)
    return [tuple(x.strip("\n").split("\0")) for x in raw.split("\1") if x.strip()]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--range"); p.add_argument("--history", action="store_true"); p.add_argument("--names-needed", action="store_true")
    o = p.parse_args(argv)
    os.chdir(git("rev-parse", "--show-toplevel").strip())
    names, out = people(), []
    for f in git("ls-files", "-z").split("\0"):
        if f and os.path.isfile(f):
            with open(f, "rb") as fh:
                look(fh.read().decode("utf-8", "replace"), names, f, out, NAMED.get(f, 0))
            look(f, names, "the file name of %s" % os.path.dirname(f), out)
    rng = "--all" if o.history else o.range or "origin/main..HEAD"
    seen = commits(rng)
    for ident, addresses, text in seen:
        if any(not FINE.fullmatch(a.strip()) for a in addresses.split("\n") if a.strip()):
            out.append("commit %s: written under a mail address that is not a GitHub noreply one (GitHub, Settings, Emails: keep my address private)" % ident)
        look(text, names, "commit %s, text" % ident, out)
    if names is None:
        print("public_check: NAMES WERE NOT CHECKED, no people list here (MACHAU_PEOPLE or ~/MBP/people)")
    for x in dict.fromkeys(out):
        print("STOP " + x)
    print("public_check: %d files' and %d commits' texts looked at, %s" % (len(git("ls-files").splitlines()), len(seen), "%d places to clean" % len(dict.fromkeys(out)) if out else "nothing about a person"))
    return 1 if out or (names is None and o.names_needed) else 0


if __name__ == "__main__":
    sys.exit(main())
