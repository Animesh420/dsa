"""Write PROGRESS.md: today's plan, streak, levels by pattern, reviews due, mistakes."""
import datetime as dt
from collections import defaultdict

from common import ROOT, level, load_ladder, parse_date, problem_files, read_header, review_log, today


def collect():
    rows = []
    for p in problem_files():
        m = read_header(p)
        if m:
            m["_path"] = p.relative_to(ROOT).as_posix()
            m["_level"] = level(m)
            rows.append(m)
    return rows


def active_days(rows):
    days = set()
    for m in rows:
        d = parse_date(m.get("date"))
        if d and m.get("result"):
            days.add(d)
        days.update(d for d, _ in review_log(m))
    return days


def streak(days):
    d = today() if today() in days else today() - dt.timedelta(days=1)
    n = 0
    while d in days:
        n += 1
        d -= dt.timedelta(days=1)
    return n


def current_week(ladder):
    cur = None
    for w in ladder["weeks"]:
        if parse_date(w["start"]) <= today():
            cur = w
    return cur


def main():
    rows = collect()
    done = {int(m["id"]) for m in rows if m.get("result") in ("solved", "hint") and m["id"].isdigit()}
    ladder = load_ladder()
    week = current_week(ladder)
    days = active_days(rows)
    due = sorted((m for m in rows if parse_date(m.get("next_review")) and parse_date(m["next_review"]) <= today()),
                 key=lambda m: m["next_review"])
    week_start = today() - dt.timedelta(days=today().weekday())
    this_week = [m for m in rows if (parse_date(m.get("date")) or dt.date.min) >= week_start and m.get("result")]

    out = [f"# DSA progress", "", f"_Updated {today().isoformat()} by `automations/progress.py`._", ""]
    out += ["## Today", ""]
    if week and week["problems"]:
        todo = [p for p in week["problems"] if p["id"] not in done]
        nxt = todo[:2]
        out.append(f"**Week {week['week']} · {week['pattern']}** ({len(week['problems']) - len(todo)}/{len(week['problems'])} done)")
        out += [f"- New: {p['id']} {p['title']} ({p['difficulty']})" for p in nxt] or ["- Week ladder complete: do a timed set"]
    elif week:
        out.append(f"**Week {week['week']} · {week['pattern']}**: 2 unseen mediums in 45 min, out loud")
    out += [f"- Review: {m['id']} {m['title']} (L{m['_level']})" for m in due[:3]]
    if len(due) > 3:
        out.append(f"- …and {len(due) - 3} more reviews due")
    out += ["", "## Scoreboard", "",
            f"| Streak | This week | Total solved | Reviews due |",
            f"|---|---|---|---|",
            f"| {streak(days)} day{'' if streak(days) == 1 else 's'} | {len(this_week)} | {len(done)} | {len(due)} |", ""]

    by = defaultdict(lambda: [0, 0, 0, 0])
    for m in rows:
        if m.get("result"):
            by[m["pattern"] or "?"][m["_level"]] += 1
    out += ["## Levels by pattern", "", "L1 solved once · L2 re-solved cold once · L3 twice", "",
            "| Pattern | L0 | L1 | L2 | L3 |", "|---|---|---|---|---|"]
    out += [f"| {k} | {v[0]} | {v[1]} | {v[2]} | {v[3]} |" for k, v in sorted(by.items())]

    out += ["", "## Problems", "", "| # | Title | Diff | Pattern | Result | Level | Next review |",
            "|---|---|---|---|---|---|---|"]
    for m in sorted(rows, key=lambda m: m.get("date") or "", reverse=True):
        out.append(f"| {m['id']} | [{m['title']}]({m['_path']}) | {m['difficulty']} | {m['pattern']} | "
                   f"{m.get('result') or '—'} | L{m['_level']} | {m.get('next_review') or '—'} |")

    mistakes = [m for m in sorted(rows, key=lambda m: m.get("date") or "", reverse=True) if m.get("mistake")]
    if mistakes:
        out += ["", "## Mistakes log (latest 10)", ""]
        out += [f"- **{m['id']} {m['title']}**: {m['mistake']}" for m in mistakes[:10]]

    (ROOT / "PROGRESS.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("PROGRESS.md updated")


if __name__ == "__main__":
    main()
