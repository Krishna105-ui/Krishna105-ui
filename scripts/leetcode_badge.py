"""Write assets/leetcode.json: a shields.io endpoint badge with the LeetCode solved count."""
import json
import urllib.request
from pathlib import Path

USER = "KrishnaKurmi_141"
QUERY = "query($u:String!){matchedUser(username:$u){submitStatsGlobal{acSubmissionNum{difficulty count}}}}"

request = urllib.request.Request(
    "https://leetcode.com/graphql",
    data=json.dumps({"query": QUERY, "variables": {"u": USER}}).encode(),
    headers={"Content-Type": "application/json", "Referer": "https://leetcode.com", "User-Agent": "Mozilla/5.0"},
)
with urllib.request.urlopen(request, timeout=30) as response:
    stats = json.load(response)["data"]["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"]
n = {s["difficulty"]: s["count"] for s in stats}  # a failed request raises above, so the old badge is kept

badge = {
    "schemaVersion": 1,
    "label": "LeetCode",
    "message": f'{n["All"]} solved · {n["Easy"]} easy · {n["Medium"]} medium · {n["Hard"]} hard',
    "color": "FFA116",
    "namedLogo": "leetcode",
    "logoColor": "white",
}
Path("assets/leetcode.json").write_text(json.dumps(badge, indent=2) + "\n", encoding="utf-8")
print(badge["message"])
