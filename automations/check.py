"""Pre-commit / CI check for problem files.

--staged : check problem files staged for commit, fill review dates, refresh PROGRESS.md
--all    : check every problem file (used by GitHub Actions)
Blocks: empty solutions, missing/invalid headers, failing tests (if pytest is installed).
"""
import importlib.util
import subprocess
import sys

from common import RESULTS, ROOT, first_review, problem_files, read_header, read_text, write_header

CODE_HINTS = ("def ", "class ")


def staged():
    out = subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
                         cwd=ROOT, capture_output=True, text=True).stdout.split()
    files = {p.relative_to(ROOT).as_posix(): p for p in problem_files()}
    return [files[f] for f in out if f in files]


def check(path, fix):
    rel = path.relative_to(ROOT).as_posix()
    errors = []
    text = read_text(path)
    m = read_header(path)
    body = text.split('"""', 2)[-1] if m else text
    if not any(h in body for h in CODE_HINTS):
        errors.append(f"{rel}: no solution code (empty file?)")
    if not m:
        return errors + [f"{rel}: missing header (copy one from any problem file)"]
    if m.get("result") not in RESULTS:
        errors.append(f"{rel}: set 'result:' to solved | hint | failed")
    elif fix and not m.get("next_review"):
        m["next_review"] = first_review(m).isoformat()
        write_header(path, m)
        print(f"{rel}: next review scheduled {m['next_review']}")
    return errors


def run_tests(paths):
    if not paths:
        return True
    if importlib.util.find_spec("pytest") is None:
        print("pytest not installed: skipping tests (pip install pytest)")
        return True
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", *map(str, paths)], cwd=ROOT)
    return r.returncode in (0, 5)  # 5 = no tests collected


def main(argv):
    mode = argv[0] if argv else "--staged"
    paths = problem_files() if mode == "--all" else staged()
    errors = [e for p in paths for e in check(p, fix=(mode == "--staged"))]
    if errors:
        print("Commit blocked:\n  " + "\n  ".join(errors))
        sys.exit(1)
    if not run_tests(paths):
        print("Commit blocked: tests failed")
        sys.exit(1)
    if mode == "--staged":
        subprocess.run([sys.executable, str(ROOT / "automations" / "progress.py")], cwd=ROOT, check=True)
        subprocess.run(["git", "add", "PROGRESS.md", *[str(p) for p in paths]], cwd=ROOT, check=True)


if __name__ == "__main__":
    main(sys.argv[1:])
