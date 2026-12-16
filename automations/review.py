"""Spaced-repetition reviews.

Usage:
    python automations/review.py              # list reviews due today
    python automations/review.py 394 ok       # you re-solved it cold
    python automations/review.py 394 fail     # you couldn't; it comes back in 3 days
"""
import sys

from common import level, next_after_review, parse_date, problem_files, read_header, today, write_header


def due():
    rows = []
    for p in problem_files():
        m = read_header(p)
        nr = parse_date(m.get("next_review")) if m else None
        if nr and nr <= today():
            rows.append((nr, m["id"], m["title"], level(m)))
    return sorted(rows)


def main(argv):
    if not argv:
        rows = due()
        if not rows:
            print("No reviews due today.")
        for nr, pid, title, lv in rows:
            print(f"{pid:>5}  {title}  (L{lv}, due {nr})")
        return
    if len(argv) != 2 or argv[1] not in ("ok", "fail"):
        sys.exit(__doc__)
    for p in problem_files():
        m = read_header(p)
        if m and m["id"] == argv[0]:
            log = (m.get("reviews") or "").strip()
            entry = f"{today().isoformat()} {argv[1]}"
            m["reviews"] = f"{log}, {entry}" if log else entry
            m["next_review"] = next_after_review(m, argv[1]).isoformat()
            write_header(p, m)
            print(f"{m['title']}: logged {argv[1]}, now L{level(m)}, next review {m['next_review']}")
            return
    sys.exit(f"No problem with id {argv[0]}")


if __name__ == "__main__":
    main(sys.argv[1:])
