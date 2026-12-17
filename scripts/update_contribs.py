"""Write the user's contribution total for the last year into the terminal card SVGs."""
import json
import os
import re
import sys
import urllib.request

CARDS = ["assets/terminal-dark.svg", "assets/terminal-light.svg"]
PATTERN = r">[\d,]+ in the last 12 months<"
QUERY = "query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions}}}}"


def fetch_total(login, token):
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if data.get("errors"):
        sys.exit(f"GitHub API error: {data['errors']}")
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]


def write_total(total):
    label = f">{total:,} in the last 12 months<"
    for path in CARDS:
        with open(path, encoding="utf-8") as f:
            svg = f.read()
        new, count = re.subn(PATTERN, label, svg)
        if count != 1:
            sys.exit(f"{path}: expected one contributions line, found {count}")
        with open(path, "w", encoding="utf-8") as f:
            f.write(new)


if __name__ == "__main__":
    if len(sys.argv) > 1:  # local test: pass a number instead of calling the API
        total = int(sys.argv[1])
    else:
        total = fetch_total(os.environ["GH_LOGIN"], os.environ["GITHUB_TOKEN"])
    write_total(total)
    print(f"Contributions in the last 12 months: {total:,}")
