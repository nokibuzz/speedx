"""Locate literal route/event/symbol hits without sending whole files to the agent."""
import argparse
from pathlib import Path
import subprocess
import sys

MARKERS = ("pom.xml", "build.gradle", "build.gradle.kts", "go.mod", "Cargo.toml",
           "package.json", "pyproject.toml", "service.yaml", "catalog-info.yaml")
EXTENSIONS = "java kt scala go ts tsx js jsx py rb rs cs php swift proto graphql yaml yml".split()
SKIP = ("vendor", "generated", "dist", "build", "node_modules", ".agents", ".claude", ".speedx")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="+", help="Distinctive literal strings, no ticket contents")
    args = parser.parse_args()
    if len(args.terms) > 4 or any(not 3 <= len(s.strip()) <= 160 or "\n" in s for s in args.terms):
        parser.error("Provide one to four short, specific terms (3–160 characters each)")
    cmd = ["git", "grep", "--no-color", "-n", "-I", "-F", "-z"]
    for term in args.terms:
        cmd.extend(["-e", term])
    cmd.extend(["--", *("*." + ext for ext in EXTENSIONS)])
    cmd.extend(":(exclude,glob)**/" + name + "/**" for name in SKIP)
    # git grep -n -z emits path NUL line number NUL source line.
    hits = {}
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        for raw in proc.stdout:
            fields = raw.split(b"\0", 2)
            if len(fields) != 3 or not fields[1].isdigit():
                continue
            path = Path(fields[0].decode(errors="replace"))
            if path in hits or not path.as_posix().isprintable():
                continue
            hits[path] = int(fields[1])
            if len(hits) == 12:
                proc.stdout.close()
                break
        rc = proc.wait()
    if len(hits) < 12 and rc not in (0, 1):
        return rc
    for path, line in hits.items():
        root = next((folder for folder in path.parents
                     if any((folder / name).is_file() for name in MARKERS)), None)
        print(f"{path.as_posix()}:{line}  module={root if root is not None else 'unknown'}")
    if len(hits) == 12:
        print("Result limit reached. Narrow the search.")
    if not hits:
        print("No matching tracked source. Check untracked files and alternate terms.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
