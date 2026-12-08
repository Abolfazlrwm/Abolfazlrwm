"""Render self-hosted GitHub profile cards.

The public stats services used by many profile READMEs are often rate-limited
or offline. This script queries the GitHub GraphQL API with the workflow token
and writes static SVG cards, so the profile never shows a broken image.

Usage:
    GITHUB_TOKEN=... python scripts/profile_cards.py --user Abolfazlrwm --out dist
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import urllib.request
from pathlib import Path

# Curated catalogs that bundle third-party code would distort the language mix.
LANGUAGE_EXCLUDED_REPOS = {"awesome-scripts"}
# Markup and generated assets say little about the code a person writes.
LANGUAGE_EXCLUDED = {"HTML", "CSS", "SCSS", "Jupyter Notebook", "Shell", "Dockerfile", "Makefile", "Batchfile", "PowerShell", "Smarty", "Mustache", "Jinja", "Procfile", "CMake", "QMake", "Nix"}

QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    name
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, after: $cursor, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      pageInfo { hasNextPage endCursor }
      nodes {
        name
        stargazerCount
        forkCount
        languages(first: 12, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""

THEMES = {
    "dark": {
        "bg_top": "#0d1117",
        "bg_bottom": "#161b22",
        "border": "#30363d",
        "title": "#e6edf3",
        "text": "#c9d1d9",
        "muted": "#8b949e",
        "accent": "#7aa2f7",
        "accent2": "#bb9af7",
        "track": "#21262d",
    },
    "light": {
        "bg_top": "#ffffff",
        "bg_bottom": "#f6f8fa",
        "border": "#d0d7de",
        "title": "#1f2328",
        "text": "#24292f",
        "muted": "#57606a",
        "accent": "#3b5bdb",
        "accent2": "#8250df",
        "track": "#eaeef2",
    },
}

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

ICONS = {
    # 16x16 GitHub Octicons paths (MIT licensed).
    "star": "M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046 2.97.719 4.192a.751.751 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25Z",
    "commit": "M11.93 8.5a4.002 4.002 0 0 1-7.86 0H.75a.75.75 0 0 1 0-1.5h3.32a4.002 4.002 0 0 1 7.86 0h3.32a.75.75 0 0 1 0 1.5Zm-1.43-.75a2.5 2.5 0 1 0-5 0 2.5 2.5 0 0 0 5 0Z",
    "pr": "M1.5 3.25a2.25 2.25 0 1 1 3 2.122v5.256a2.251 2.251 0 1 1-1.5 0V5.372A2.25 2.25 0 0 1 1.5 3.25Zm5.677-.177L9.573.677A.25.25 0 0 1 10 .854V2.5h1A2.5 2.5 0 0 1 13.5 5v5.628a2.251 2.251 0 1 1-1.5 0V5a1 1 0 0 0-1-1h-1v1.646a.25.25 0 0 1-.427.177L7.177 3.427a.25.25 0 0 1 0-.354Z",
    "repo": "M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z",
    "people": "M2 5.5a3.5 3.5 0 1 1 5.898 2.549 5.508 5.508 0 0 1 3.034 4.084.75.75 0 1 1-1.482.235 4 4 0 0 0-7.9 0 .75.75 0 0 1-1.482-.236A5.507 5.507 0 0 1 3.102 8.05 3.493 3.493 0 0 1 2 5.5ZM11 4a3.001 3.001 0 0 1 2.22 5.018 5.01 5.01 0 0 1 2.56 3.012.749.749 0 0 1-.885.954.752.752 0 0 1-.549-.514 3.507 3.507 0 0 0-2.522-2.372.75.75 0 0 1-.574-.73v-.352a.75.75 0 0 1 .416-.672A1.5 1.5 0 0 0 11 5.5.75.75 0 0 1 11 4Zm-5.5-.5a2 2 0 1 0-.001 3.999A2 2 0 0 0 5.5 3.5Z",
    "flame": "M9.533.753V.752c.217 2.385 1.463 3.626 2.653 4.81C13.37 6.74 14.498 7.863 14.498 10c0 3.5-3 6-6.5 6S1.5 13.512 1.5 10c0-1.298.536-2.56 1.425-3.286.235-.192.578-.164.778.064.636.727 1.15 1.123 1.534 1.311.255-1.96 1.282-3.5 2.354-4.712C8.682 2.135 9.31 1.43 9.533.753ZM8 14.5c2.761 0 5-1.79 5-4.5 0-1.5-.712-2.239-1.889-3.416-1.002-1.002-2.282-2.282-2.91-4.34-.384.638-.856 1.17-1.307 1.68-1.118 1.264-2.244 2.537-1.889 5.093a.75.75 0 0 1-1.142.731c-.584-.375-1.2-.888-1.818-1.56C3.026 8.55 3 9.274 3 10c0 2.71 2.239 4.5 5 4.5Z",
}


def fetch(login: str, token: str) -> dict:
    repos: list[dict] = []
    cursor = None
    user: dict = {}
    while True:
        payload = json.dumps({"query": QUERY, "variables": {"login": login, "cursor": cursor}}).encode()
        request = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={
                "Authorization": f"bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": "profile-cards",
            },
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            body = json.load(response)
        if body.get("errors"):
            raise RuntimeError(body["errors"])
        user = body["data"]["user"]
        page = user["repositories"]
        repos.extend(page["nodes"])
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]
    user["repositories"] = repos
    return user


def streaks(days: list[dict], today: dt.date) -> tuple[int, int]:
    counts = {dt.date.fromisoformat(day["date"]): day["contributionCount"] for day in days}
    longest = run = 0
    for day in sorted(counts):
        run = run + 1 if counts[day] > 0 else 0
        longest = max(longest, run)
    current = 0
    cursor = today if counts.get(today, 0) > 0 else today - dt.timedelta(days=1)
    while counts.get(cursor, 0) > 0:
        current += 1
        cursor -= dt.timedelta(days=1)
    return current, longest


def summarize(user: dict, login: str) -> dict:
    repos = [repo for repo in user["repositories"] if repo["name"].lower() != login.lower()]
    calendar = user["contributionsCollection"]["contributionCalendar"]
    days = [day for week in calendar["weeks"] for day in week["contributionDays"]]
    current, longest = streaks(days, dt.datetime.now(dt.timezone.utc).date())

    languages: dict[str, dict] = {}
    for repo in repos:
        if repo["name"] in LANGUAGE_EXCLUDED_REPOS:
            continue
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in LANGUAGE_EXCLUDED:
                continue
            entry = languages.setdefault(name, {"size": 0, "color": edge["node"]["color"] or "#8b949e"})
            entry["size"] += edge["size"]

    return {
        "stars": sum(repo["stargazerCount"] for repo in repos),
        "forks": sum(repo["forkCount"] for repo in repos),
        "projects": len(repos),
        "followers": user["followers"]["totalCount"],
        "contributions": calendar["totalContributions"],
        "commits": user["contributionsCollection"]["totalCommitContributions"],
        "pull_requests": user["contributionsCollection"]["totalPullRequestContributions"],
        "current_streak": current,
        "longest_streak": longest,
        "languages": sorted(languages.items(), key=lambda item: item[1]["size"], reverse=True),
    }


def frame(width: int, height: int, theme: dict, title: str, body: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(title)}">
  <title>{html.escape(title)}</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{theme['bg_top']}"/>
      <stop offset="1" stop-color="{theme['bg_bottom']}"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{theme['accent']}"/>
      <stop offset="1" stop-color="{theme['accent2']}"/>
    </linearGradient>
  </defs>
  <style>
    text {{ font-family: {FONT}; }}
    .title {{ font-size: 17px; font-weight: 600; fill: {theme['title']}; }}
    .label {{ font-size: 13px; fill: {theme['muted']}; }}
    .value {{ font-size: 20px; font-weight: 700; fill: {theme['text']}; }}
    .lang {{ font-size: 12.5px; fill: {theme['text']}; }}
    .pct {{ font-size: 12px; fill: {theme['muted']}; }}
    .note {{ font-size: 10.5px; fill: {theme['muted']}; }}
  </style>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="12" fill="url(#bg)" stroke="{theme['border']}"/>
  <rect x="24" y="46" width="36" height="3" rx="1.5" fill="url(#accent)"/>
  <text x="24" y="34" class="title">{html.escape(title)}</text>
{body}
</svg>
"""


def stats_card(data: dict, theme: dict, updated: str) -> str:
    items = [
        ("star", "Stars earned", data["stars"]),
        ("people", "Contributions (12 months)", data["contributions"]),
        ("commit", "Commits (12 months)", data["commits"]),
        ("pr", "Pull requests (12 months)", data["pull_requests"]),
        ("repo", "Original public projects", data["projects"]),
        ("flame", "Streak: current / longest", f"{data['current_streak']} / {data['longest_streak']} days"),
    ]
    cells = []
    for index, (icon, label, value) in enumerate(items):
        column, row = index % 2, index // 2
        x, y = 24 + column * 238, 74 + row * 52
        value_text = f"{value:,}" if isinstance(value, int) else value
        cells.append(
            f'  <g transform="translate({x},{y})">'
            f'<rect width="34" height="34" rx="9" fill="{theme["track"]}"/>'
            f'<path transform="translate(9,9)" fill="{theme["accent"]}" d="{ICONS[icon]}"/>'
            f'<text x="46" y="14" class="label">{html.escape(label)}</text>'
            f'<text x="46" y="34" class="value">{html.escape(value_text)}</text></g>'
        )
    cells.append(f'  <text x="24" y="{238}" class="note">Self-hosted card · updated {updated}</text>')
    return frame(495, 250, theme, "GitHub activity", "\n".join(cells))


def languages_card(data: dict, theme: dict, limit: int = 8) -> str:
    top = data["languages"][:limit]
    total = sum(entry["size"] for _, entry in data["languages"]) or 1
    parts = []
    x = 24.0
    bar_width = 447.0
    parts.append(f'  <clipPath id="bar"><rect x="24" y="68" width="{bar_width}" height="10" rx="5"/></clipPath>')
    parts.append(f'  <rect x="24" y="68" width="{bar_width}" height="10" rx="5" fill="{theme["track"]}"/>')
    segments = []
    for name, entry in top:
        width = bar_width * entry["size"] / total
        segments.append(f'<rect x="{x:.2f}" y="68" width="{max(width, 0):.2f}" height="10" fill="{entry["color"]}"/>')
        x += width
    parts.append('  <g clip-path="url(#bar)">' + "".join(segments) + "</g>")
    for index, (name, entry) in enumerate(top):
        column, row = index % 2, index // 2
        px, py = 24 + column * 238, 112 + row * 30
        percent = 100 * entry["size"] / total
        parts.append(
            f'  <g transform="translate({px},{py})">'
            f'<circle cx="6" cy="-4" r="6" fill="{entry["color"]}"/>'
            f'<text x="20" y="0" class="lang">{html.escape(name)}</text>'
            f'<text x="200" y="0" text-anchor="end" class="pct">{percent:.1f}%</text></g>'
        )
    parts.append('  <text x="24" y="238" class="note">By code size across original repositories (forks and curated catalogs excluded)</text>')
    return frame(495, 250, theme, "Most used languages", "\n".join(parts))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--user", required=True)
    parser.add_argument("--out", default="dist")
    args = parser.parse_args()
    token = os.environ["GITHUB_TOKEN"]

    data = summarize(fetch(args.user, token), args.user)
    updated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for name, theme in THEMES.items():
        (out / f"stats-{name}.svg").write_text(stats_card(data, theme, updated), encoding="utf-8")
        (out / f"languages-{name}.svg").write_text(languages_card(data, theme), encoding="utf-8")
    summary = {key: value for key, value in data.items() if key != "languages"}
    summary["languages"] = [name for name, _ in data["languages"][:8]]
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
