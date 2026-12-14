"""Install reversible, project-local Speedx skills. Standard library only."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile

SOURCE = Path(__file__).resolve().parents[1]
STATE = ".speedx/install.json"
GUIDE = "AGENTS.md"
CLAUDE = ".claude/rules/speedx.md"
START = b"<!-- speedx:start -->"
END = b"<!-- speedx:end -->"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def bundle():
    files = {}
    names = []
    for doc in sorted((SOURCE / "skills").glob("*/SKILL.md")):
        name = doc.parent.name
        if doc.parent.is_symlink() or not (doc.parent / "agents/openai.yaml").is_file():
            raise ValueError(f"Invalid skill directory: {name}")
        names.append(name)
        for file in sorted(doc.parent.rglob("*")):
            if file.is_symlink():
                raise ValueError(f"Unexpected source link: {file}")
            if not file.is_file() or file.suffix not in {".md", ".yaml", ".py"}:
                continue
            rel = file.relative_to(SOURCE).as_posix()
            data = file.read_bytes()
            for base in (".agents", ".claude"):
                files[f"{base}/{rel}"] = data
    groups = json.loads((SOURCE / "skills.sh.json").read_bytes())["groupings"]
    expected = sorted(name for group in groups for name in group["skills"])
    if names != expected or "ticket" not in names:
        raise ValueError("Incomplete Speedx checkout")
    files[CLAUDE] = (SOURCE / "defaults/always-on.md").read_bytes()
    return names, files


def target(root, rel):
    path = root
    for part in Path(rel).parts:
        path = path / part
        if path.is_symlink() or getattr(path, "is_junction", lambda: False)():
            raise ValueError(f"Refusing a linked path: {path}")
    path.resolve().relative_to(root)
    return path


def read(path):
    return path.read_bytes() if path.exists() else None


def replace(path, data):
    if data is None:
        path.unlink()
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        tmp = Path(out.name)
        out.write(data)
    try:
        if path.exists():
            tmp.chmod(path.stat().st_mode)
        os.replace(tmp, path)
    finally:
        if tmp.exists():
            tmp.unlink()


def plan(root, remove):
    names, files = bundle()
    state = read(target(root, STATE))
    prior = json.loads(state) if state is not None else {}
    if state is not None and prior.get("format") != 1:
        raise ValueError("Unknown Speedx installation record")
    if remove and state is None:
        raise ValueError("No project installation to remove")
    if not remove and read(target(root, "AGENTS.override.md")):
        raise ValueError("AGENTS.override.md masks project defaults. Resolve it before installation.")

    # Restrict paths to this checkout, even if project state was edited.
    hashes = prior.get("files", {})
    if set(hashes) - set(files):
        raise ValueError("Unknown installed paths. Remove with the original Speedx version first.")
    changes = {}
    for rel, data in files.items():
        path = target(root, rel)
        old = read(path)
        if rel in hashes:
            if old is None or digest(old) != hashes[rel]:
                raise ValueError(f"Missing or locally modified Speedx file: {rel}")
        elif old is not None:
            raise ValueError(f"Existing file outside Speedx management: {rel}")
        if remove and rel not in hashes:
            continue
        new = None if remove else data
        if new != old:
            changes[path] = (old, new)

    guide = target(root, GUIDE)
    old = read(guide)
    body = old or b""
    created = prior.get("created_guide", old is None)
    block = b"\n\n" + START + b"\n" + files[CLAUDE].strip() + b"\n" + END + b"\n"
    if prior:
        if body.count(START) != 1 or body.count(END) != 1:
            raise ValueError("Missing or duplicate Speedx markers in AGENTS.md")
        start = body.index(START) - 2
        end = body.index(END) + len(END) + 1
        if start < 0 or digest(body[start:end]) != prior["block"]:
            raise ValueError("Locally modified Speedx defaults in AGENTS.md")
        body = body[:start] + (b"" if remove else block) + body[end:]
    else:
        if START in body or END in body:
            raise ValueError("Unmanaged Speedx marker in AGENTS.md")
        body.decode("utf-8")
        body += block
    if remove and created and not body:
        body = None
    if body != old:
        changes[guide] = (old, body)
    parents = {parent for rel in [*files, STATE] for parent in Path(rel).parents if parent != Path(".")}
    created_dirs = {p for p in parents if not (root / p).exists() or
                    p.as_posix() in prior.get("created_dirs", [])}
    record = {"format": 1, "created_dirs": sorted(p.as_posix() for p in created_dirs),
              "created_guide": created, "block": digest(block),
              "files": {key: digest(data) for key, data in files.items()}}
    new = None if remove else (json.dumps(record, indent=2, sort_keys=True) + "\n").encode()
    if state != new:
        changes[target(root, STATE)] = (state, new)
    return names, changes, {root / p for p in created_dirs}


def apply(changes, created_dirs):
    done = []
    try:
        for path, (old, new) in changes.items():
            if read(path) != old:
                raise ValueError(f"Concurrent edit: {path}")
            replace(path, new)
            done.append(path)
    except (OSError, ValueError):
        for path in reversed(done):
            replace(path, changes[path][0])
        raise
    for path, (_, new) in changes.items():
        if new is None:
            parent = path.parent
            while parent in created_dirs:
                try:
                    parent.rmdir()
                except OSError:
                    break
                parent = parent.parent


def main():
    # Redirected Windows consoles can use a legacy code page.
    sys.stdout.reconfigure(errors="backslashreplace")
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--project", type=Path, required=True, help="Existing project root")
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Verify a previous install without writes")
    mode.add_argument("--dry-run", action="store_true", help="Check conflicts without writes")
    mode.add_argument("--remove", action="store_true", help="Remove only managed files and rules")
    args = cli.parse_args()
    root = args.project.resolve(strict=True)
    if not root.is_dir() or SOURCE in root.parents or root in (Path.home().resolve(), SOURCE, Path(root.anchor)):
        raise ValueError("Select a project directory outside the Speedx checkout")
    names, changes, created_dirs = plan(root, args.remove)
    if args.check and changes:
        raise ValueError(f"Project setup missing or out of date ({len(changes)} files)")
    if args.dry_run:
        print(f"Would change {len(changes)} files in {root}. No writes.")
        return
    apply(changes, created_dirs)
    if args.remove:
        print(f"Removed Speedx project configuration from {root}")
        return
    if plan(root, False)[1]:
        raise ValueError("Installation failed readback")
    print(f"Verified {len(names)} skills for Codex, Claude Code and Cursor in {root}. "
          f"Changed {len(changes)} files. Start a fresh session.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, ValueError, AttributeError, TypeError) as exc:
        sys.exit(f"Speedx setup stopped: {exc}")
