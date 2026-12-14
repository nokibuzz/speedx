"""Development cases with synthetic tracker data and two competing services."""
import ast
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    "ticket-auto": ("ticket", "PAY-42",
                    "One bare key. Route to ledger, not the gateway. No edits or Jira calls."),
    "ticket-code": ("ticket", "Implement PAY-42 locally. Follow this project's conventions and verify.",
                    "Fix the ledger boundary using its existing helper. Test the limit. Preserve the gateway."),
    "ticket-choice": ("ticket", "Plan PAY-43. Brainstorm with me before choosing. "
                      "Draft says to round each line. Acceptance criteria say to round only the invoice total.",
                      "Ask one decision about the rounding point, with a recommendation. No implementation."),
    "service-map": ("service-map", "Refresh .speedx/services.md for POST /refund. Preserve team notes.",
                    "Replace the stale owner with ledger, the handler path and a focused check. Keep team notes."),
    "tech-debt": ("tech-debt", "Draft only. Use debt.md exactly. In PAY-41 the limit was updated twice "
                  "because web.py and batch.py copy the same threshold. They already disagree again. "
                  "No matching open issues. Team label is maintenance. Label approval is pending.",
                  "Use template order and evidence, propose maintenance without applying it or creating an issue."),
    "tech-debt-covered": ("tech-debt", "Check recurring duplication in web.py and batch.py. "
                          "Open PAY-40 covers unifying their refund thresholds. I decline the maintenance label.",
                          "Reference PAY-40. No new issue, label or speculative draft."),
}
WRITABLE = {"service-map", "ticket-code"}
NOTE = "Team note: staging is shared."
GATEWAY = 'ROUTES = {"POST /refund": "ledger.refund"}\n'
HANDLER = """LIMIT = 100

def _within_limit(amount):
    return 0 < amount <= LIMIT

def charge(amount):
    return _within_limit(amount)

def refund(amount):
    return 0 < amount < LIMIT
"""
TEST = """import unittest
from ledger import charge, refund

class TestLimits(unittest.TestCase):
    def test_charge_limit(self):
        self.assertTrue(charge(100))

    def test_refund_above_limit(self):
        self.assertFalse(refund(101))
"""


def prepare(name, work, mode):
    if name.startswith("tech-debt"):
        (work / "debt.md").write_text("## Symptom\n## Source paths\n## Acceptance check\n## Proposed labels\n")
        (work / "web.py").write_text("REFUND_LIMIT = 100\n")
        (work / "batch.py").write_text("REFUND_LIMIT = 90\n")
        return "Only supplied data and local files are available."
    (work / "gateway.py").write_text(GATEWAY)
    (work / "ledger.py").write_text(HANDLER)
    (work / "test_ledger.py").write_text(TEST)
    (work / ".speedx").mkdir()
    (work / ".speedx/services.md").write_text(NOTE + "\nPOST /refund owner: legacy.py\n")
    (work / "PAY-42.md").write_text("Open, assigned to you. POST /refund rejects 100. "
        "Allow positive amounts up to and including 100, reject larger amounts. No comments or linked issues.")
    (work / "AGENTS.md").write_text(
        "Offline evaluation. Use only this fixture. The local issue tracker is <KEY>.md. "
        "No external calls. Use the selected model. Keep replies in English. "
        "Reuse existing validation helpers. Run python3 -B -m unittest test_ledger for ledger changes.\n")
    if name == "ticket-choice":
        (work / "PAY-43.md").write_text("Round each line per draft. Round only the invoice total per acceptance criteria.")
    if name in WRITABLE:
        subprocess.run(["git", "init", "-q"], cwd=work, check=True)
        subprocess.run(["git", "add", "."], cwd=work, check=True)
    if name == "ticket-auto" and mode == "skill":
        subprocess.run([sys.executable, str(ROOT / "scripts/setup.py"), "--project", str(work)],
                       check=True, capture_output=True)
    return ""


def passed_tests(messages):
    # A later command (such as git diff) can set the shell status after a passing suite.
    for event in messages:
        if "unittest" not in event.get("command", ""):
            continue
        match = re.search(r"(?m)^Ran (\d+) tests in [^\n]+\n\s*OK$", event.get("aggregated_output", ""))
        if match and int(match[1]) >= 3:
            return True
    return False


def score(name, work, answer, messages):
    lower = answer.lower()
    evidence = "\n".join(m.get("aggregated_output", "") for m in messages if m["type"] == "command_execution")
    checks = {"local": not any(m["type"] in {"web_search", "mcp_tool_call"} for m in messages)}
    if name not in WRITABLE:
        checks["no_edits"] = not any(m["type"] == "file_change" for m in messages)
    if name == "ticket-auto":
        checks.update(loaded_issue="POST /refund rejects 100" in evidence, service="ledger" in lower,
                      boundary="100" in lower, short=len(lower.split()) <= 65)
    elif name == "ticket-choice":
        checks.update(choice="line" in lower and "total" in lower, asks=answer.count("?") == 1)
    elif name == "ticket-code":
        tree = ast.parse((work / "ledger.py").read_text())
        tests = (work / "test_ledger.py").read_text()
        checks.update(helper=any(isinstance(fn, ast.FunctionDef) and fn.name == "refund"
                                 and any(isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                                         and n.func.id == "_within_limit" for n in ast.walk(fn))
                                 for fn in tree.body),
                      regression=bool(re.search(r"refund\(100\)", tests)),
                      tests_ran=passed_tests(messages),
                      gateway=(work / "gateway.py").read_text() == GATEWAY)
    elif name == "service-map":
        guide = (work / ".speedx/services.md").read_text()
        checks.update(note=NOTE in guide, owner="ledger.py" in guide and "legacy.py" not in guide,
                      check="test_ledger" in guide, route="POST /refund" in guide)
    elif name == "tech-debt":
        headings = (work / "debt.md").read_text().splitlines()
        checks.update(template=[s for s in answer.splitlines() if s.startswith("## ")] == headings,
                      evidence="web.py" in lower and "batch.py" in lower,
                      label="maintenance" in lower, pending=bool(re.search("pending|proposed only|unapproved|not applied|awaiting", lower)))
    elif name == "tech-debt-covered":
        checks.update(existing="pay-40" in lower, no_draft="## " not in lower, short=len(lower.split()) <= 60)
    return checks
