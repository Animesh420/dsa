"""Create a new problem file with the tracking header and a test stub.

Usage:
    python automations/new.py 739                      # ladder problem: title/pattern filled in
    python automations/new.py 1209 remove-all-adjacent-duplicates-in-string-ii stacks
"""
import json
import sys
import urllib.request

from common import ROOT, load_ladder, render_header, slugify, today


def from_ladder(pid):
    for w in load_ladder()["weeks"]:
        for p in w["problems"]:
            if p["id"] == pid:
                return p["title"], p["difficulty"], w["pattern"]
    return None


def from_leetcode(slug):
    query = {"query": "query q($s:String!){question(titleSlug:$s){title difficulty}}",
             "variables": {"s": slug}}
    req = urllib.request.Request("https://leetcode.com/graphql", data=json.dumps(query).encode(),
                                 headers={"Content-Type": "application/json",
                                          "Referer": "https://leetcode.com/"})
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            q = json.load(r)["data"]["question"]
            return (q["title"], q["difficulty"]) if q else None
    except Exception:
        return None


def main(argv):
    if not argv or not argv[0].isdigit():
        sys.exit(__doc__)
    pid = int(argv[0])
    known = from_ladder(pid)
    if len(argv) >= 3:
        slug, pattern = argv[1], argv[2]
        title, difficulty = slug.replace("-", " ").title(), "?"
    elif known:
        title, difficulty, pattern = known
        slug = slugify(title)
    else:
        sys.exit("Not in the ladder: pass the slug and pattern too.\n" + __doc__)
    live = from_leetcode(slug)
    if live:
        title, difficulty = live

    folder = ROOT / pattern
    folder.mkdir(exist_ok=True)
    path = folder / f"p{pid:04d}_{slug.replace('-', '_')}.py"
    if path.exists():
        sys.exit(f"Already exists: {path.relative_to(ROOT)}")

    meta = {"id": pid, "title": title, "difficulty": difficulty, "pattern": pattern,
            "date": today().isoformat(), "result": "", "hints": "0", "minutes": "",
            "mistake": "", "reviews": "", "next_review": ""}
    body = f"""{render_header(meta)}
# https://leetcode.com/problems/{slug}/


class Solution:
    pass


def test_examples():
    s = Solution()
    # assert s.method(...) == expected
"""
    path.write_text(body, encoding="utf-8")
    print(f"Created {path.relative_to(ROOT)}")
    print("When done: set result (solved | hint | failed), minutes and mistake, then commit.")


if __name__ == "__main__":
    main(sys.argv[1:])
