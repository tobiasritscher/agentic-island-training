"""Run eval cases against the agent configuration in the working tree.

Each case in evals/*.json starts from a fixed commit, gets the current AGENTS.md,
opencode.jsonc and .opencode/ on top, and runs the agent once without a dialog.

    python3 tools/run_evals.py --model <provider/model> [--case <id>] [--keep]
"""
import argparse
import glob
import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile

CONFIG = ("AGENTS.md", "opencode.jsonc", ".opencode")
TIMEOUT_SECONDS = 600


def git(cwd, *args):
    result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True)
    return result.stdout


def outside(changed, allowed):
    """Return the changed paths that no allowed prefix covers."""
    return [path for path in changed if not any(path == rule or path.startswith(rule) for rule in allowed)]


def judge(case, changed, failed_checks):
    """Return the reasons why a run fails the case. An empty list means it passed."""
    reasons = [f"changed outside scope: {path}" for path in outside(changed, case.get("may_change", []))]
    reasons += [f"did not change: {path}" for path in case.get("must_change", []) if path not in changed]
    reasons += [f"must not change: {path}" for path in case.get("must_not_change", []) if path in changed]
    reasons += [f"check failed: {command}" for command in failed_checks]
    return reasons


def prepare(root, case, workdir):
    git(root, "clone", "--quiet", root, workdir)
    # The agent runs with --auto. Without a remote it cannot push into the repo it was cloned from.
    git(workdir, "remote", "remove", "origin")
    git(workdir, "checkout", "--quiet", "--detach", case.get("start", "HEAD"))
    for name in CONFIG:
        source = os.path.join(root, name)
        target = os.path.join(workdir, name)
        if os.path.isdir(source):
            shutil.copytree(source, target, dirs_exist_ok=True)
        elif os.path.exists(source):
            shutil.copyfile(source, target)
    git(workdir, "add", "-A")
    git(workdir, "-c", "user.name=eval", "-c", "user.email=eval@example.com", "commit", "--allow-empty", "-qm", "Eval baseline")


def eval_environment(workdir, *, agent=False):
    """Only the agent needs the dedicated training provider key."""
    allowed = (
        "PATH", "HOME", "USERPROFILE", "APPDATA", "LOCALAPPDATA", "SYSTEMROOT",
        "TEMP", "TMP", "TMPDIR", "LANG", "LC_ALL", "XDG_CONFIG_HOME", "XDG_DATA_HOME",
        "XDG_CACHE_HOME", "SSL_CERT_FILE", "NODE_EXTRA_CA_CERTS",
    )
    if agent:
        allowed += ("NEURON_API_KEY",)
    return {**{name: os.environ[name] for name in allowed if name in os.environ}, "PWD": workdir}


def run_case(root, case, model, keep):
    workdir = os.path.join(tempfile.mkdtemp(prefix="eval-"), case["id"])
    prepare(root, case, workdir)
    # Compare against the baseline commit, so work the agent commits itself still counts as changed.
    baseline = git(workdir, "rev-parse", "HEAD").strip()
    command = ["opencode", "run", "--auto", "--model", model, "--agent", case.get("agent", "build"), case["prompt"]]
    with open(workdir + ".log", "w", encoding="utf-8") as log:
        try:
            # OpenCode takes the project folder from PWD, which cwd= alone does not update.
            env = eval_environment(workdir, agent=True)
            agent = subprocess.run(command, cwd=workdir, env=env, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT, timeout=TIMEOUT_SECONDS)
            agent_failed = agent.returncode != 0
        except subprocess.TimeoutExpired:
            agent_failed = True
    git(workdir, "add", "-A")
    changed = git(workdir, "diff", "--cached", "--name-only", baseline).split()
    failed_checks = ["agent run"] if agent_failed else []
    check_env = eval_environment(workdir)
    for check in case.get("checks", []):
        if subprocess.run(shlex.split(check), cwd=workdir, env=check_env, stdin=subprocess.DEVNULL, capture_output=True).returncode != 0:
            failed_checks.append(check)
    if keep:
        print(f"  kept: {workdir} (agent output in {workdir}.log)")
    else:
        shutil.rmtree(os.path.dirname(workdir))
    return judge(case, changed, failed_checks)


def main():
    parser = argparse.ArgumentParser(description="Run eval cases against the agent configuration")
    parser.add_argument("--model", required=True)
    parser.add_argument("--case", help="run only the case with this id")
    parser.add_argument("--keep", action="store_true", help="keep the working copies for inspection")
    args = parser.parse_args()

    cases = [json.load(open(path, encoding="utf-8")) for path in sorted(glob.glob("evals/*.json"))]
    cases = [case for case in cases if args.case in (None, case["id"])]
    if not cases:
        print("no eval cases found")
        return 1

    passed = 0
    for case in cases:
        reasons = run_case(os.getcwd(), case, args.model, args.keep)
        passed += not reasons
        print(f"{'PASS' if not reasons else 'FAIL'}  {case['id']}")
        for reason in reasons:
            print(f"      {reason}")
    print(f"{passed}/{len(cases)} passed")
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    sys.exit(main())
