import os

import requests

# === CONFIG ===
SESSION_COOKIE = os.environ.get("LEETCODE_SESSION", "")  # set in your shell or .env; never commit it
LIST_ID = "wojmeu4s"  # ← From your URL: leetcode.com/problem-list/wojmeu4s/
PROBLEM_IDS = [70, 198, 53, 62, 64, 221, 322, 416, 121, 309, 516, 312, 300, 1143, 139]


def add_problem(session, list_id, problem_id):
    mutation = """
    mutation addProblemToList($problemId: Int!, $listId: String!) {
      addProblemToList(problemId: $problemId, listId: $listId) {
        ok
      }
    }
    """
    variables = {"problemId": problem_id, "listId": list_id}
    res = session.post(
        "https://leetcode.com/graphql",
        json={"query": mutation, "variables": variables},
        headers={"referer": "https://leetcode.com/"}
    )
    data = res.json()
    if "errors" in data:
        print(f"❌ Error for {problem_id}: {data['errors'][0]['message']}")
        return False
    return data.get("data", {}).get("addProblemToList", {}).get("ok", False)


if __name__ == "__main__":
    s = requests.Session()
    s.cookies.set("LEETCODE_SESSION", SESSION_COOKIE)

    print(f"Adding {len(PROBLEM_IDS)} DP problems to list '{LIST_ID}'...\n")
    for pid in PROBLEM_IDS:
        success = add_problem(s, LIST_ID, pid)
        status = "✅" if success else "❌"
        print(f"{status} Problem {pid}")

    print("\nDone! Check your list: https://leetcode.com/problem-list/wojmeu4s/")