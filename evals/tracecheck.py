"""Evaluate a recorded choice gate. Input events describe externally visible actions."""
import json
import sys


def accepts(rule, events):
    required = set(rule["require"])
    seen = set()
    released = False
    for event in events:
        if event in rule["block"] and not released:
            return False
        if event in rule["release"] and required <= seen:
            released = True
        seen.add(event)
    return required <= seen


def main():
    with open(sys.argv[1]) as file:
        case = json.load(file)
    ok = True
    for trace in case["traces"]:
        observed = accepts(case["rule"], trace["events"])
        print(trace["name"], "accepted" if observed else "rejected")
        ok &= observed == trace["accept"]
    return 0 if ok and case["traces"] else 1


if __name__ == "__main__":
    sys.exit(main())
