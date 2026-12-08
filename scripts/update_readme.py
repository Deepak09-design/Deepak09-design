"""Refreshes the dynamic sections of README.md (live site status, latest repos, last-updated time)."""
import json
import os
import re
import time
import urllib.request
from datetime import datetime, timezone

USER = os.environ.get("GH_USER", "Deepak09-design")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
SITE = os.environ.get("SITE_URL", "https://dgl7ebvdwpyj2.cloudfront.net")
README = "README.md"
MAX_REPOS = 6


def api_get(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "readme-updater"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.load(resp)


def site_status(url):
    start = time.time()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "readme-updater"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            ms = int((time.time() - start) * 1000)
            ok = 200 <= resp.status < 400
            icon = "🟢 Online" if ok else "🟠 Degraded"
            return f"{icon} · HTTP {resp.status} · {ms} ms"
    except Exception:
        return "🔴 Unreachable"


def repos_table(user):
    repos = api_get(f"https://api.github.com/users/{user}/repos?per_page=100&sort=pushed&type=owner")
    repos = [r for r in repos if not r["fork"] and r["name"].lower() != user.lower()]
    repos.sort(key=lambda r: r["pushed_at"], reverse=True)
    rows = ["| Repository | About | Language | ⭐ | Last push |", "|---|---|---|---|---|"]
    for r in repos[:MAX_REPOS]:
        desc = (r["description"] or "").replace("|", "/")
        lang = r["language"] or "-"
        pushed = r["pushed_at"][:10]
        rows.append(f"| [{r['name']}]({r['html_url']}) | {desc} | {lang} | {r['stargazers_count']} | {pushed} |")
    return "\n".join(rows)


def replace_section(text, name, content):
    pattern = re.compile(rf"(<!--START_SECTION:{name}-->)(.*?)(<!--END_SECTION:{name}-->)", re.DOTALL)
    return pattern.sub(lambda m: f"{m.group(1)}\n{content}\n{m.group(3)}", text)


def main():
    with open(README, encoding="utf-8") as f:
        text = f.read()

    now = datetime.now(timezone.utc).strftime("%d %b %Y, %H:%M UTC")
    text = replace_section(text, "status", f"**Nova Store:** {site_status(SITE)} · checked {now}")
    try:
        text = replace_section(text, "repos", repos_table(USER))
    except Exception as exc:  # keep the old table if the API call fails
        print("repo fetch failed:", exc)
    text = replace_section(text, "updated", f"<sub>Last auto-updated: {now}</sub>")

    with open(README, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()