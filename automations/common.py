"""Shared helpers: problem files, headers, levels and review scheduling."""
import datetime as dt
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {"automations", ".git", ".github", ".githooks", ".idea", "venv", ".venv", "__pycache__"}
KEYS = ["id", "title", "difficulty", "pattern", "date", "result", "hints",
        "minutes", "mistake", "reviews", "next_review"]
RESULTS = {"solved", "hint", "failed"}
FILE_RE = re.compile(r"^p\d{4}_.+\.py$")
HEADER_RE = re.compile(r'\A\s*"""[ \t]*\r?\n(.*?)\r?\n[ \t]*"""', re.S)

# spaced repetition: first review after solving, then after each passed review
FIRST_GAP = {"solved": 7, "hint": 3, "failed": 3}
PASS_GAPS = [21, 45, 90]
FAIL_GAP = 3


def today():
    return dt.date.today()


def parse_date(s):
    try:
        return dt.date.fromisoformat(s.strip())
    except (ValueError, AttributeError):
        return None


def problem_files():
    out = []
    for p in ROOT.rglob("*.py"):
        rel = p.relative_to(ROOT)
        if set(rel.parts) & SKIP_DIRS:
            continue
        if FILE_RE.match(p.name):
            out.append(p)
    return sorted(out)


def read_text(path):
    with open(path, "r", encoding="utf-8", newline="") as f:
        return f.read()


def read_header(path):
    m = HEADER_RE.match(read_text(path))
    if not m:
        return None
    meta = {k: "" for k in KEYS}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta


def render_header(meta, nl="\n"):
    lines = ['"""'] + [f"{k}: {meta.get(k, '')}".rstrip() for k in KEYS] + ['"""']
    return nl.join(lines)


def write_header(path, meta):
    text = read_text(path)
    nl = "\r\n" if "\r\n" in text else "\n"
    m = HEADER_RE.match(text)
    header = render_header(meta, nl)
    text = header + text[m.end():] if m else header + nl + nl + text
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def review_log(meta):
    """[(date, 'ok'|'fail'), ...] from 'reviews: 2026-12-21 ok, 2026-12-28 fail'."""
    out = []
    for part in (meta.get("reviews") or "").split(","):
        bits = part.split()
        if len(bits) == 2 and parse_date(bits[0]) and bits[1] in ("ok", "fail"):
            out.append((parse_date(bits[0]), bits[1]))
    return out


def level(meta):
    passes = sum(1 for _, r in review_log(meta) if r == "ok")
    if meta.get("result") == "solved" or passes:
        return 3 if passes >= 2 else 2 if passes == 1 else 1
    return 0


def first_review(meta):
    start = parse_date(meta.get("date")) or today()
    return start + dt.timedelta(days=FIRST_GAP.get(meta.get("result"), 3))


def next_after_review(meta, outcome, on=None):
    on = on or today()
    if outcome == "fail":
        return on + dt.timedelta(days=FAIL_GAP)
    streak = 0
    for _, r in reversed(review_log(meta)):
        if r != "ok":
            break
        streak += 1
    return on + dt.timedelta(days=PASS_GAPS[min(streak - 1, len(PASS_GAPS) - 1)])


def load_ladder():
    with open(ROOT / "automations" / "ladder.json", encoding="utf-8") as f:
        return json.load(f)


def slugify(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
