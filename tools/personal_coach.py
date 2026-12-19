"""Private one-seat update alongside the Team Coach installer. No staff data in Git."""
import argparse
import json
import os
from pathlib import Path
import re
import runpy
import shlex
import socket
import stat
import subprocess
import tempfile

HOME = Path.home()
BASE = "personal-coach/SKILL-base.md"


def check(ok):
    if not ok:
        raise ValueError("Personal Coach refused unsafe source, seat or destination")


def valid_slug(slug):
    return isinstance(slug, str) and re.fullmatch("[a-z0-9][a-z0-9-]{0,42}", slug)


def allowed(name, slug):
    if name in (BASE, f"personal-coach/people/{slug}.md"):
        return True
    parts = name.split("/")
    return (parts[0] == "library" and len(parts) > 1 and name.endswith(".md")
            and all(re.fullmatch(r"[\w][\w .-]*", p) and not p.endswith((" ", "."))
                    and p.casefold().split(".")[0] not in {"bil", "personal", "private", "con", "aux", "nul", "prn"}
                    and not re.fullmatch(r"(com|lpt)\d", p, re.I) for p in parts[1:]))


def bundle(home, slug):
    check(valid_slug(slug))
    root = home / "MBP/roles/coach"
    files = {}

    def visit(path):
        # Never follow aliases, even on a parent directory or a hard-linked note.
        check(path.resolve(strict=True) == home.resolve() / path.relative_to(home))
        if path.is_dir():
            check(path == root / "library" or root / "library" in path.parents)
            for child in sorted(path.iterdir()):
                if not child.name.startswith("."):
                    visit(child)
            return
        name = path.relative_to(root).as_posix()
        check(allowed(name, slug) and path.is_file() and path.stat().st_nlink == 1)
        files[name] = path.read_text(encoding="utf-8")
        check(files[name].strip())

    for name in (BASE, f"personal-coach/people/{slug}.md", "library"):
        visit(root / name)
    return files


def identity(home=HOME):
    cfg = json.loads((home / ".config/mbp-coach/collector.json").read_text(encoding="utf-8-sig"))
    account = json.loads((home / ".claude.json").read_text(encoding="utf-8"))["oauthAccount"]["emailAddress"].lower()
    check(cfg.get("separate_company_profile") is True and valid_slug(cfg.get("person"))
          and re.fullmatch(r"[a-z0-9._+-]+@machau\.in", account) and cfg["company_emails"] == [account])
    return dict(person=cfg["person"], email=account,
                machine=re.sub("[^a-z0-9-]", "-", socket.gethostname().split(".")[0].lower()))


def install(data, home=HOME):
    seat = identity(home)
    check(data["seat"] == seat)
    slug, files = seat["person"], data["files"]
    check(BASE in files and f"personal-coach/people/{slug}.md" in files)
    cfg = home / ".config/mbp-coach"
    check(cfg.resolve() == home.resolve() / ".config/mbp-coach")
    target = cfg / "training"
    check(not target.is_symlink() and (not target.exists() or (target / "seat.json").is_file()))
    if target.exists():
        # Only replace a previous snapshot for this seat, never an unrelated tree.
        check(json.loads((target / "seat.json").read_text()) == seat)
        for existing in target.rglob("*"):
            name = existing.relative_to(target).as_posix()
            check(not existing.is_symlink() and (existing.is_dir() or name == "seat.json" or allowed(name, slug)))
    with tempfile.TemporaryDirectory(dir=cfg) as tmp:
        new, old = Path(tmp) / "new", Path(tmp) / "old"
        new.mkdir(mode=0o700)
        for name, body in files.items():
            check(allowed(name, slug) and body.strip())
            path = new / name
            path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            with path.open("x", encoding="utf-8") as out:
                out.write(body)
            path.chmod(stat.S_IREAD)
        (new / "library").mkdir(exist_ok=True)
        (new / "seat.json").write_text(json.dumps(seat), encoding="utf-8")
        (new / "seat.json").chmod(stat.S_IREAD)
        if target.exists():
            target.rename(old)
        try:
            new.rename(target)
        except OSError:
            if old.exists():
                old.rename(target)
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug", nargs="?")
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--mac", action="store_true")
    modes.add_argument("--windows", type=Path, metavar="PRIVATE_OUTPUT")
    modes.add_argument("--install", type=Path, metavar="PRIVATE_BUNDLE")
    args = parser.parse_args()
    if args.install:
        install(json.loads(args.install.read_text(encoding="utf-8")))
        return
    check(valid_slug(args.slug))
    provision = runpy.run_path(str(HOME / "os/scheduled/coach-sessions/provision-collector.py"))
    check(provision["cs"].gate_local()[0])
    args.ssh, args.sid_approved = None, False
    device = provision["approved_device"](args)
    seat = {k: device[k] for k in ("person", "machine", "email")}
    data = json.dumps(dict(seat=seat, files=bundle(HOME, args.slug))).encode()
    if args.windows:
        check(args.windows.resolve().parent == (HOME / "MBP/private/coach").resolve())
        with os.fdopen(os.open(args.windows, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "wb") as out:
            out.write(data)
        return
    args.ssh = (device["ssh"], seat["email"])
    check(provision["approved_device"](args) == device)
    # Authenticate the installed seat before transmitting any notes. Recheck at install.
    source = "__name__ = 'receiver'\nimport sys\n" + Path(__file__).read_text(encoding="utf-8") + "\n"

    def remote(code, payload=b""):
        return subprocess.run(["ssh", "-oBatchMode=yes", "-oStrictHostKeyChecking=yes", device["ssh"],
                               "/usr/bin/python3 -I -c " + shlex.quote(source + code)],
                              input=payload, stdout=subprocess.PIPE, check=True).stdout

    check(json.loads(remote("print(json.dumps(identity()))")) == seat)
    remote("install(json.load(sys.stdin))", data)


if __name__ == "__main__":
    main()
