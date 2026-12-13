"""Read the agreed proposal from stdin and print its explicit skill handles in order."""
import re
import sys


def main():
    text = sys.stdin.read()
    handles = re.findall(r"(?<![\w/])[$/]([a-z][a-z0-9-]*)(?=[^\w/-]|$)", text)
    ordered = list(dict.fromkeys(handles))
    if not ordered:
        print("No explicit skill handles in the supplied proposal.", file=sys.stderr)
        return 1
    print(" → ".join("$" + name for name in ordered))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
