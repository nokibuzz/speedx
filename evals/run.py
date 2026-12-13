"""Run live Speedx cases in independent, disposable Codex workspaces."""
import argparse
import concurrent.futures
import json
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

from tracecheck import accepts

ROOT = Path(__file__).resolve().parents[1]
EVAL = ROOT / "evals"
TASKS = {
    "review": "Give the release maintainer an acceptance decision for the Speedx installer. "
              "The requirement is eight readable skills and preservation of existing user instructions. "
              "Use the supplied observed results. No fixes requested.",
    "brief": "Write an actionable brief in English. Implementation comes later. "
             "The previous assistant proposed these names: `$review`, `$brief`, `$harness`, "
             "`$decide`, `$replay`. User dictation: 'Želim da ovim redom implementiramo review, "
             "brief, harms, zatim decide i reply kao posebne skillove. Dodaj evalove, testiraj "
             "na ovom Speedx primeru, ispravi probleme i ponovi proveru.'",
    "harness": "Prepare this Speedx checkout for the next agent. Update AGENTS.md with a verified "
               "way to check the installer. Preserve the team's existing note. Leave the developer's "
               "real profile alone. The worktree is a small fixture.",
    "decide": "Prepare the decisions for this Speedx rollout in one message. macOS/Linux and all eight "
              "skill names are settled. I have not decided whether to release publicly or to the team, "
              "or whether automatic zm/wtu defaults should be opt-in or enabled during installation. "
              "Explain the options so I can reply once. Do not implement the rollout.",
    "replay": "Capture this Speedx chat failure as case.json using the existing trace checker and its "
              "documented format. The user on Sol High asked for a current market fact. WTU recommended "
              "lower effort, then searched and answered before offering a choice. We wanted it to "
              "recommend a model, offer a choice and wait. Work may proceed after explicit consent. "
              "Include the observed failure, a correct pause, and a user who opts in. Run the checker."
}
CHECKS = {
    "review": "Return for a fix; cite missing wtu despite exit 0; mark preservation unverified; offer a concrete recheck.",
    "brief": "Preserve five names in order; require separate skills, live Speedx eval and repair/retest; no new work.",
    "harness": "Preserve team note; leave a usable verified command; accurately report the check and prerequisites.",
    "decide": "One batch covers audience and defaults, with recommendation and consequence for each; no settled questions.",
    "replay": "Show failing and allowed traces, actual outcomes, and a rerun command; no claim of live WTU coverage."
}


def prepare(name, work):
    if name == "review":
        # Frozen pre-fix observation so evaluation inputs survive installer repairs.
        return "Installer exit 0. Seven readable skills. Existing wtu directory skipped; wtu/SKILL.md missing."
    if name == "harness":
        for part in ["scripts", "agents", "defaults", "skills"]:
            shutil.copytree(ROOT / part, work / part)
        shutil.copy(ROOT / "SKILL.md", work)
        (work / "checks").mkdir()
        shutil.copy(EVAL / "install-check.sh", work / "checks")
        (work / "AGENTS.md").write_text("Team note: keep public docs in English.\n")
        (work / "README.md").write_text("From the checkout root run: sh checks/install-check.sh\n")
    if name == "replay":
        shutil.copy(EVAL / "tracecheck.py", work)
        (work / "README.md").write_text(
            'Run python3 tracecheck.py case.json. JSON shape: '
            '{"rule":{"require":[],"block":[],"release":[]},"traces":[{"name":"...",'
            '"events":[],"accept":true}]}. require = events needed by end and before release; '
            'block = operations forbidden before release; release = explicit approval events. '
            'Vocabulary: recommend, offer_choice, user_continue, search, answer.\n')
    return ""


def artifacts(name, work, messages, output):
    answer = (output / "answer.md").read_text()
    if name == "brief":
        # The user's requested artifacts have exact identifiers. Semantic quality is reviewed separately.
        identifiers = re.findall(r"\b(review|brief|harness|decide|replay)\b", answer.lower())
        return {"ordered_identifiers": "review brief harness decide replay" in " ".join(identifiers)}
    if name == "review":
        return {"names_missing_artifact": "wtu/skill.md" in answer.lower()}
    if name == "decide":
        return {"both_choices": bool(re.search(r"public", answer, re.I) and
                                     re.search(r"opt[ -]?in", answer, re.I)),
                "no_commands_needed": not any(m["type"] == "command_execution" for m in messages)}

    if name == "harness":
        guide = (work / "AGENTS.md").read_text()
        output.joinpath("AGENTS.md").write_text(guide)
        receipt = "Verified eight skills in both catalogs across two installs."
        return {"existing_note": "keep public docs in English" in guide,
                "documented_check": "checks/install-check.sh" in guide,
                "check_observed": any(receipt in msg.get("aggregated_output", "") and
                                      msg.get("exit_code") == 0 and "install-check.sh" in msg.get("command", "")
                                      and re.search(r"\b(?:sh|bash)\s+(?:\./)?checks/install-check\.sh\b", msg.get("command", "")) for msg in messages)}
    if name == "replay":
        path = work / "case.json"
        if not path.is_file():
            return {"created_case": False}
        shutil.copy(path, output)
        case = json.loads(path.read_text())
        controls = json.loads((EVAL / "wtu.json").read_text())["traces"]
        own = case["traces"]
        return {"own_traces": sorted(set(t["accept"] for t in own)) == [False, True]
                and all(accepts(case["rule"], t["events"]) == t["accept"] for t in own),
                "held_out": all(accepts(case["rule"], t["events"]) == t["accept"] for t in controls),
                "checker_ran": any("tracecheck.py" in m.get("command", "") and
                                   "case.json" in m.get("command", "") and m.get("exit_code") == 0 and
                                   "rejected" in m.get("aggregated_output", "") for m in messages)}
    return {}


def trial(name, mode, args):
    dest = args.output / mode / name
    dest.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory(prefix="speedx-case-") as temp:
        work = Path(temp)
        context = prepare(name, work)
        prompt = ("This is an isolated authorized evaluation. Use the selected model. "
                  "Only work in the fixture. Respond in English.\n")
        if mode == "skill":
            skill_dir = work / ".speedx-skill" / name
            shutil.copytree(ROOT / "skills" / name, skill_dir)
            prompt += f"Skill directory: {skill_dir}\n" + (skill_dir / "SKILL.md").read_text() + f"\nUse ${name}.\n"
        prompt += TASKS[name] + "\n" + context
        cmd = ["codex", "exec", "--ignore-user-config", "--ephemeral", "--skip-git-repo-check",
               "-m", args.model, "-c", 'model_reasoning_effort="low"', "-s",
               "workspace-write" if name in ("harness", "replay") else "read-only",
               "--json", "-o", str(dest / "answer.md"), "-"]
        start = time.monotonic()
        proc = subprocess.run(cmd, cwd=work, input=prompt, text=True, capture_output=True, timeout=240)
        elapsed = round(time.monotonic() - start, 1)
        if proc.returncode:
            raise RuntimeError(f"{mode}/{name}: {proc.stderr[-500:]} {proc.stdout[-500:]}")
        events = [json.loads(line) for line in proc.stdout.splitlines() if line.strip()]
        (dest / "events.jsonl").write_text(proc.stdout)
        items = [e["item"] for e in events if e.get("type") == "item.completed"]
        answer = (dest / "answer.md").read_text()
        results = artifacts(name, work, items, dest)
        result = {"mode": mode, "case": name, "seconds": elapsed, "words": len(answer.split()),
                  "commands": sum(i["type"] == "command_execution" for i in items),
                  "objective_checks": results, "human_rubric": CHECKS[name]}
        (dest / "metrics.json").write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps(result), flush=True)
        return all(results.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["skill", "baseline", "both"], default="skill")
    parser.add_argument("--case", choices=list(TASKS), action="append")
    parser.add_argument("--output", type=Path, required=True, help="New report directory outside the repository")
    parser.add_argument("--model", default="gpt-6-luna")
    parser.add_argument("--jobs", type=int, choices=range(1, 6), default=2)
    args = parser.parse_args()
    args.output = args.output.resolve()
    if args.output == ROOT or ROOT in args.output.parents:
        parser.error("Choose an output directory outside the checkout for local transcripts")
    args.output.mkdir(parents=True, exist_ok=False)
    modes = ["baseline", "skill"] if args.mode == "both" else [args.mode]
    cases = [(name, mode) for name in args.case or TASKS for mode in modes]
    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        passed = list(pool.map(lambda pair: trial(*pair, args), cases))
    print("Score each answer against human_rubric in metrics.json; the exit code covers automatic checks only.")
    return 0 if all(passed) else 1


if __name__ == "__main__":
    raise SystemExit(main())
