#!/usr/bin/env python3
"""Refresh repository and public activity feeds in the profile README."""
import json, os, sys
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

README = "README.md"
OWNER = os.environ.get("GITHUB_REPOSITORY", "Deepak09-design/Deepak09-design").split("/")[0]
TOKEN = os.environ.get("GITHUB_TOKEN", "")
API = "https://api.github.com"

def github_get(path):
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "Deepak-Profile-Automation"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    try:
        with urlopen(Request(API + path, headers=headers), timeout=25) as response:
            return json.loads(response.read().decode("utf-8"))
    except (HTTPError, URLError, TimeoutError) as exc:
        print(f"GitHub API error: {exc}", file=sys.stderr)
        return None

def safe(value):
    return str(value or "").replace("|", r"\|").replace("\r", " ").replace("\n", " ").strip()

def when(value):
    if not value: return "date unavailable"
    try: date = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError: return "date unavailable"
    seconds = max(0, int((datetime.now(timezone.utc) - date).total_seconds()))
    if seconds < 3600: return f"{max(1, seconds // 60)} min ago"
    if seconds < 86400: return f"{seconds // 3600} hr ago"
    if seconds < 2592000: return f"{seconds // 86400} days ago"
    return date.strftime("%d %b %Y")

def repositories():
    data = github_get(f"/users/{OWNER}/repos?type=owner&sort=updated&direction=desc&per_page=100")
    if data is None: return None
    profile = f"{OWNER}/{OWNER}".lower()
    data = [r for r in data if not r.get("fork") and r.get("full_name", "").lower() != profile]
    data.sort(key=lambda r: r.get("pushed_at") or "", reverse=True)
    rows = ["| Repository | What it is | Language | Last push |", "|---|---|---|---|"]
    for repo in data[:6]:
        rows.append(f"| [{safe(repo.get('name'))}]({repo.get('html_url', '')}) | {safe(repo.get('description')) or 'Project repository'} | {safe(repo.get('language')) or '—'} | {when(repo.get('pushed_at'))} |")
    return "\n".join(rows) if len(rows) > 2 else "_No public project repositories to show yet._"

def event_line(event):
    kind, payload = event.get("type", ""), event.get("payload") or {}
    full = (event.get("repo") or {}).get("name", "")
    repo = full.split("/", 1)[-1] or "repository"
    url = f"https://github.com/{full}"
    if kind == "PushEvent":
        n = len(payload.get("commits") or [])
        action = f"Pushed {n} commit{'s' if n != 1 else ''}"
        branch = (payload.get("ref") or "").replace("refs/heads/", "")
        if branch: action += f" to `{safe(branch)}`"
    elif kind == "CreateEvent": action = f"Created {safe(payload.get('ref_type') or 'a resource')}"
    elif kind == "PullRequestEvent": action = f"Pull request {safe(payload.get('action') or 'updated')}"
    elif kind == "IssuesEvent": action = f"Issue {safe(payload.get('action') or 'updated')}"
    elif kind == "IssueCommentEvent": action = "Commented on an issue or pull request"
    elif kind == "WatchEvent": action = "Starred a repository"
    elif kind == "ForkEvent": action = "Forked a repository"
    elif kind == "ReleaseEvent": action = "Published a release"
    else: return None
    return f"- **{action}** in [{safe(repo)}]({url}) · {when(event.get('created_at'))}"

def activity():
    events = github_get(f"/users/{OWNER}/events/public?per_page=30")
    if events is None: return None
    lines = [line for event in events if (line := event_line(event))][:7]
    return "\n".join(lines) if lines else "_No recent public activity is available from GitHub yet._"

def replace(content, section, value):
    start, end = f"<!--START_SECTION:{section}-->", f"<!--END_SECTION:{section}-->"
    if start not in content or end not in content: raise ValueError(f"README markers missing for {section}")
    before, rest = content.split(start, 1)
    _, after = rest.split(end, 1)
    return before + start + "\n" + value.strip() + "\n" + end + after

def main():
    if len(sys.argv) != 2 or sys.argv[1] not in {"repos", "activity"}:
        raise SystemExit("Usage: python scripts/update_readme.py repos|activity")
    if not os.path.isfile(README): raise SystemExit("Run from profile repository root")
    with open(README, encoding="utf-8") as f: content = f.read()
    value = repositories() if sys.argv[1] == "repos" else activity()
    if value is None: raise SystemExit("API request failed; README left unchanged")
    updated = replace(content, sys.argv[1], value)
    if updated != content:
        with open(README, "w", encoding="utf-8", newline="\n") as f: f.write(updated)
        print(f"Updated {sys.argv[1]} section")
    else: print(f"{sys.argv[1]} section already current")

if __name__ == "__main__": main()
