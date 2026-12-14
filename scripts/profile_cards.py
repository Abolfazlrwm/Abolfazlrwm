"""Render the self-hosted images used by the GitHub profile README.

Public stats services are often rate-limited or offline, so a daily GitHub
Action runs this script and publishes static SVGs to the `output` branch:

* neofetch.svg              terminal card with ASCII astronaut and live stats
* card-<repo>-<lang>-<theme>.svg   featured project cards (en/fa, dark/light)
* languages-<theme>.svg     language mix across original repositories
* hafez-<theme>.svg         a Hafez couplet of the day (data from the Nasim project)

Usage:
    GITHUB_TOKEN=... python scripts/profile_cards.py --config profile.json --out dist
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import random
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HAFEZ_URL = "https://raw.githubusercontent.com/Abolfazlrwm/Nasim/main/packages/core/src/nasim/data/hafez.json"
FALLBACK_COUPLET = ("الا یا ایها الساقی ادر کاسا و ناولها", "که عشق آسان نمود اول ولی افتاد مشکل ها", 1, 1)

# Curated catalogs that bundle third-party code would distort the language mix.
LANGUAGE_EXCLUDED_REPOS = {"awesome-scripts"}
# Markup, build files and generated assets say little about the code a person writes.
LANGUAGE_EXCLUDED = {
    "HTML", "CSS", "SCSS", "Jupyter Notebook", "Shell", "Dockerfile", "Makefile", "Batchfile",
    "PowerShell", "Smarty", "Mustache", "Jinja", "Procfile", "CMake", "QMake", "Nix", "NSIS",
    "Inno Setup", "Blade", "HCL", "Go Template",
}

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,'JetBrains Mono','Cascadia Code',SFMono-Regular,Consolas,'Liberation Mono',monospace"
PERSIAN = "Vazirmatn,'Noto Naskh Arabic','Segoe UI',Tahoma,'Geeza Pro',sans-serif"
PERSIAN_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

THEMES = {
    "dark": {
        "bg_top": "#0d1117", "bg_bottom": "#161b22", "border": "#30363d", "title": "#e6edf3",
        "text": "#c9d1d9", "muted": "#8b949e", "accent": "#7aa2f7", "accent2": "#bb9af7",
        "track": "#21262d", "tag_bg": "#1f2a48", "tag_text": "#9ab8ff", "star": "#e3b341",
    },
    "light": {
        "bg_top": "#ffffff", "bg_bottom": "#f6f8fa", "border": "#d0d7de", "title": "#1f2328",
        "text": "#24292f", "muted": "#57606a", "accent": "#3b5bdb", "accent2": "#8250df",
        "track": "#eaeef2", "tag_bg": "#e7edff", "tag_text": "#3b5bdb", "star": "#bf8700",
    },
}

# 16x16 GitHub Octicons paths (MIT licensed).
ICON_REPO = "M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z"
ICON_STAR = "M8 .25a.75.75 0 0 1 .673.418l1.882 3.815 4.21.612a.75.75 0 0 1 .416 1.279l-3.046 2.97.719 4.192a.751.751 0 0 1-1.088.791L8 12.347l-3.766 1.98a.75.75 0 0 1-1.088-.79l.72-4.194L.818 6.374a.75.75 0 0 1 .416-1.28l4.21-.611L7.327.668A.75.75 0 0 1 8 .25Z"
ICON_FORK = "M5 5.372v.878c0 .414.336.75.75.75h4.5a.75.75 0 0 0 .75-.75v-.878a2.25 2.25 0 1 1 1.5 0v.878a2.25 2.25 0 0 1-2.25 2.25h-1.5v2.128a2.251 2.251 0 1 1-1.5 0V8.5h-1.5A2.25 2.25 0 0 1 3.5 6.25v-.878a2.25 2.25 0 1 1 1.5 0ZM5 3.25a.75.75 0 1 0-1.5 0 .75.75 0 0 0 1.5 0Zm6.75.75a.75.75 0 1 0 0-1.5.75.75 0 0 0 0 1.5Zm-3 8.75a.75.75 0 1 0-1.5 0 .75.75 0 0 0 1.5 0Z"

QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    createdAt
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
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
        primaryLanguage { name color }
        languages(first: 12, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


# --------------------------------------------------------------------------- data


def http_json(url: str, payload: dict | None = None, token: str | None = None) -> dict:
    headers = {"User-Agent": "profile-cards"}
    data = None
    if payload is not None:
        data = json.dumps(payload).encode()
        headers["Content-Type"] = "application/json"
    if token:
        headers["Authorization"] = f"bearer {token}"
    request = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(request, timeout=40) as response:
        return json.load(response)


def fetch_user(login: str, token: str) -> dict:
    repos: list[dict] = []
    cursor = None
    while True:
        body = http_json("https://api.github.com/graphql", {"query": QUERY, "variables": {"login": login, "cursor": cursor}}, token)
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


def uptime(since: dt.date, today: dt.date) -> str:
    years = today.year - since.year
    months = today.month - since.month
    days = today.day - since.day
    if days < 0:
        months -= 1
        previous_month = (today.replace(day=1) - dt.timedelta(days=1))
        days += previous_month.day
    if months < 0:
        years -= 1
        months += 12
    parts = []
    for amount, unit in ((years, "year"), (months, "month"), (days, "day")):
        if amount:
            parts.append(f"{amount} {unit}{'s' if amount != 1 else ''}")
    return ", ".join(parts) or "0 days"


def summarize(user: dict, login: str, today: dt.date) -> dict:
    repos = [repo for repo in user["repositories"] if repo["name"].lower() != login.lower()]
    calendar = user["contributionsCollection"]["contributionCalendar"]
    days = [day for week in calendar["weeks"] for day in week["contributionDays"]]
    current, longest = streaks(days, today)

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
        "repos": {repo["name"]: repo for repo in repos},
        "stars": sum(repo["stargazerCount"] for repo in repos),
        "projects": len(repos),
        "followers": user["followers"]["totalCount"],
        "contributions": calendar["totalContributions"],
        "commits": user["contributionsCollection"]["totalCommitContributions"],
        "pull_requests": user["contributionsCollection"]["totalPullRequestContributions"],
        "current_streak": current,
        "longest_streak": longest,
        "created": dt.datetime.fromisoformat(user["createdAt"].replace("Z", "+00:00")).date(),
        "languages": sorted(languages.items(), key=lambda item: item[1]["size"], reverse=True),
    }


def couplet_of_the_day(today: dt.date) -> tuple[str, str, int, int]:
    try:
        poems = http_json(HAFEZ_URL)["poems"]
    except Exception as error:  # network hiccup: keep the card, use a known couplet
        print(f"Hafez data unavailable ({error}); using the fallback couplet")
        return FALLBACK_COUPLET
    rng = random.Random(today.toordinal())
    candidates = [
        (first, second, poem["id"], index + 1)
        for poem in poems
        for index, (first, second) in enumerate(poem["couplets"])
        if max(len(first), len(second)) <= 38
    ]
    return rng.choice(candidates)


# --------------------------------------------------------------------------- svg helpers


def wrap(text: str, limit: int, max_lines: int) -> list[str]:
    words, lines, line = text.split(), [], ""
    for word in words:
        candidate = f"{line} {word}".strip()
        if len(candidate) <= limit:
            line = candidate
            continue
        lines.append(line)
        line = word
    if line:
        lines.append(line)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(".,;:،") + "…"
    return lines


def themed_frame(width: int, height: int, theme: dict, label: str, body: str, extra_style: str = "") -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{esc(label)}">
  <title>{esc(label)}</title>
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
    text {{ font-family: {SANS}; }}
    .title {{ font-size: 17px; font-weight: 700; fill: {theme['title']}; }}
    .body {{ font-size: 13.5px; fill: {theme['text']}; }}
    .muted {{ font-size: 12px; fill: {theme['muted']}; }}
    .note {{ font-size: 10.5px; fill: {theme['muted']}; }}
    .fa {{ font-family: {PERSIAN}; }}
{extra_style}
  </style>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="12" fill="url(#bg)" stroke="{theme['border']}"/>
{body}
</svg>
"""


# --------------------------------------------------------------------------- cards


def neofetch_card(config: dict, data: dict, art: dict, today: dt.date) -> str:
    width = 960
    char_w, line_h, size = 9.0, 19.0, 15
    columns = 62
    info_x = 372
    top = 78

    top_languages = ", ".join(name for name, _ in data["languages"][:5])
    replacements = {"{uptime}": uptime(data["created"], today), "{languages}": top_languages}

    def dotted(key: str, value: str, total: int = columns) -> str:
        dots = max(2, total - len(key) - len(value) - 3)
        return (
            f'<tspan class="key">{esc(key)}</tspan><tspan class="dots"> {"." * dots} </tspan>'
            f'<tspan class="value">{esc(value)}</tspan>'
        )

    def stat_pair(left: tuple[str, str], right: tuple[str, str]) -> str:
        half = 29
        return dotted(*left, total=half) + '<tspan class="dots"> | </tspan>' + dotted(*right, total=half)

    def rule(label: str) -> str:
        return f'<tspan class="section">- {esc(label)} </tspan><tspan class="dots">{"—" * (columns - len(label) - 3)}</tspan>'

    lines = [
        f'<tspan class="handle">{esc(config["handle"])}</tspan>',
        f'<tspan class="dots">{"—" * columns}</tspan>',
    ]
    for key, value in config["info"]:
        for token, replacement in replacements.items():
            value = value.replace(token, replacement)
        lines.append(dotted(key, value))
    lines.append("")
    lines.append(rule("Contact"))
    for key, value in config["contact"]:
        lines.append(dotted(key, value))
    lines.append("")
    lines.append(rule("GitHub Stats"))
    lines.append(stat_pair(("Repos", str(data["projects"])), ("Stars", f"{data['stars']:,}")))
    lines.append(stat_pair(("Commits (1y)", f"{data['commits']:,}"), ("Followers", f"{data['followers']:,}")))
    lines.append(stat_pair(("PRs (1y)", f"{data['pull_requests']:,}"), ("Streak", f"{data['current_streak']} days")))

    info = "\n".join(
        f'  <text x="{info_x}" y="{top + index * line_h:.1f}" xml:space="preserve">{line}</text>'
        for index, line in enumerate(lines)
        if line
    )
    last_y = top + (len(lines) - 1) * line_h
    height = int(last_y + line_h * 2.4)

    art_rows = art["rows"]
    art_top = top + ((len(lines) - len(art_rows)) * line_h) / 2
    art_lines = []
    for y, row in enumerate(art_rows):
        spans, run_color, run_text = [], None, ""
        for char, color in row:
            if color != run_color and run_text:
                spans.append((run_color, run_text))
                run_text = ""
            run_color = color
            run_text += char
        spans.append((run_color, run_text))
        twinkle = ' class="twinkle"'
        rendered = "".join(
            f'<tspan fill="{color}"{twinkle if color == "#565f89" and chunk.strip() else ""}>{esc(chunk)}</tspan>'
            for color, chunk in spans
        )
        art_lines.append(f'  <text x="34" y="{art_top + y * line_h:.1f}" xml:space="preserve">{rendered}</text>')

    cursor_x = info_x + 0
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="neofetch-style profile card for Abolfazl Ranjbaran">
  <title>abolfazl@github — neofetch</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b1020"/>
      <stop offset="1" stop-color="#141a2e"/>
    </linearGradient>
  </defs>
  <style>
    text {{ font: {size}px {MONO}; fill: #c0caf5; }}
    .handle {{ fill: #9ece6a; font-weight: 700; }}
    .key {{ fill: #7aa2f7; }}
    .dots {{ fill: #3b4261; }}
    .value {{ fill: #c0caf5; }}
    .section {{ fill: #bb9af7; font-weight: 700; }}
    .bar {{ font: 12px {MONO}; fill: #565f89; }}
    .twinkle {{ animation: twinkle 3s ease-in-out infinite; }}
    @keyframes twinkle {{ 50% {{ opacity: .25; }} }}
    .cursor {{ animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
  </style>
  <rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="14" fill="url(#bg)" stroke="#2a3050" stroke-width="1.5"/>
  <path d="M1 15 A14 14 0 0 1 15 1 H{width - 15} A14 14 0 0 1 {width - 1} 15 V38 H1 Z" fill="#11162a"/>
  <line x1="1" y1="38" x2="{width - 1}" y2="38" stroke="#232a45"/>
  <circle cx="24" cy="20" r="6" fill="#ff5f57"/>
  <circle cx="44" cy="20" r="6" fill="#febc2e"/>
  <circle cx="64" cy="20" r="6" fill="#28c840"/>
  <text x="{width / 2}" y="24" text-anchor="middle" class="bar">abolfazl@github: ~ — neofetch</text>
{chr(10).join(art_lines)}
{info}
  <text x="{info_x}" y="{last_y + line_h * 1.4:.1f}" xml:space="preserve"><tspan class="handle">$</tspan></text>
  <rect class="cursor" x="{cursor_x + 2 * char_w:.1f}" y="{last_y + line_h * 1.4 - 13:.1f}" width="9" height="16" fill="#9ece6a"/>
</svg>
"""


def project_card(project: dict, repo: dict | None, theme: dict, lang: str) -> str:
    width, height = 440, 196
    persian = lang == "fa"
    stars = repo["stargazerCount"] if repo else 0
    forks = repo["forkCount"] if repo else 0
    language = (repo or {}).get("primaryLanguage") or {"name": "", "color": "#8b949e"}
    title = project["title_fa"] if persian else project["title"]
    tag = project["tag_fa"] if persian else project["tag"]
    description = project["fa"] if persian else project["en"]
    lines = wrap(description, 60 if persian else 58, 3)[:3]

    tag_width = (len(tag) * (8.5 if persian else 7.2)) + 18
    if persian:
        header = (
            f'  <path transform="translate({width - 40},22) scale(1)" fill="{theme["muted"]}" d="{ICON_REPO}"/>\n'
            f'  <text x="{width - 48}" y="35" direction="rtl" class="title fa">{esc(title)}</text>\n'
            f'  <rect x="22" y="20" width="{tag_width:.0f}" height="20" rx="10" fill="{theme["tag_bg"]}"/>\n'
            f'  <text x="{22 + tag_width / 2:.1f}" y="34" text-anchor="middle" class="tag fa">{esc(tag)}</text>'
        )
        body = "\n".join(
            f'  <text x="{width - 24}" y="{72 + index * 22}" direction="rtl" class="body fa">{esc(line)}</text>'
            for index, line in enumerate(lines)
        )
    else:
        header = (
            f'  <path transform="translate(24,22)" fill="{theme["muted"]}" d="{ICON_REPO}"/>\n'
            f'  <text x="48" y="35" class="title">{esc(title)}</text>\n'
            f'  <rect x="{width - 22 - tag_width:.1f}" y="20" width="{tag_width:.0f}" height="20" rx="10" fill="{theme["tag_bg"]}"/>\n'
            f'  <text x="{width - 22 - tag_width / 2:.1f}" y="34" text-anchor="middle" class="tag">{esc(tag)}</text>'
        )
        body = "\n".join(
            f'  <text x="24" y="{72 + index * 21}" class="body">{esc(line)}</text>'
            for index, line in enumerate(lines)
        )

    link_hint = "مشاهدهٔ مخزن ←" if persian else "View repository →"
    stack_line = (
        f'  <text x="{width - 24}" y="136" text-anchor="end" class="stack" direction="ltr">{esc(project["stack"])}</text>'
        if persian
        else f'  <text x="24" y="136" class="stack">{esc(project["stack"])}</text>'
    )
    footer = stack_line + "\n" + (
        f'  <line x1="24" y1="148" x2="{width - 24}" y2="148" stroke="{theme["border"]}"/>\n'
        f'  <circle cx="30" cy="170" r="6" fill="{language["color"] or theme["muted"]}"/>\n'
        f'  <text x="42" y="174" class="muted">{esc(language["name"])}</text>\n'
        f'  <path transform="translate({150},162)" fill="{theme["star"]}" d="{ICON_STAR}"/>\n'
        f'  <text x="{172}" y="174" class="muted">{stars:,}</text>\n'
        f'  <path transform="translate({212},162)" fill="{theme["muted"]}" d="{ICON_FORK}"/>\n'
        f'  <text x="{233}" y="174" class="muted">{forks:,}</text>\n'
        f'  <text x="{width - 24}" y="174" text-anchor="end" class="muted">{esc(link_hint)}</text>'
    )
    style = (
        f"    .tag {{ font-size: 10.5px; font-weight: 700; letter-spacing: .4px; fill: {theme['tag_text']}; }}\n"
        f"    .stack {{ font: 600 11.5px {MONO}; fill: {theme['accent']}; }}\n"
        f"    .fa.body {{ font-size: 14px; }}\n"
        f"    .fa.tag {{ letter-spacing: 0; font-size: 11px; }}"
    )
    label = f"{project['title']} — {project['en']}"
    return themed_frame(width, height, theme, label, f"{header}\n{body}\n{footer}", style)


def languages_card(data: dict, theme: dict, limit: int = 8) -> str:
    width, height = 495, 250
    top = data["languages"][:limit]
    total = sum(entry["size"] for _, entry in data["languages"]) or 1
    bar_width = 447.0
    parts = [
        '  <text x="24" y="34" class="title">Most used languages</text>',
        '  <rect x="24" y="46" width="36" height="3" rx="1.5" fill="url(#accent)"/>',
        f'  <clipPath id="bar"><rect x="24" y="68" width="{bar_width}" height="10" rx="5"/></clipPath>',
        f'  <rect x="24" y="68" width="{bar_width}" height="10" rx="5" fill="{theme["track"]}"/>',
    ]
    x, segments = 24.0, []
    for _, entry in top:
        segment = bar_width * entry["size"] / total
        segments.append(f'<rect x="{x:.2f}" y="68" width="{segment:.2f}" height="10" fill="{entry["color"]}"/>')
        x += segment
    parts.append('  <g clip-path="url(#bar)">' + "".join(segments) + "</g>")
    for index, (name, entry) in enumerate(top):
        column, row = index % 2, index // 2
        px, py = 24 + column * 238, 112 + row * 30
        parts.append(
            f'  <g transform="translate({px},{py})"><circle cx="6" cy="-4" r="6" fill="{entry["color"]}"/>'
            f'<text x="20" y="0" class="body">{esc(name)}</text>'
            f'<text x="200" y="0" text-anchor="end" class="muted">{100 * entry["size"] / total:.1f}%</text></g>'
        )
    parts.append('  <text x="24" y="236" class="note">By code size across original repositories · forks and curated catalogs excluded</text>')
    return themed_frame(width, height, theme, "Most used languages", "\n".join(parts))


def hafez_card(couplet: tuple[str, str, int, int], theme: dict, today: dt.date) -> str:
    width, height = 495, 250
    first, second, ghazal, verse = couplet
    reference = f"غزل {ghazal} · بیت {verse}".translate(PERSIAN_DIGITS)
    parts = [
        f'  <path transform="translate(24,19) scale(.8125)" fill="{theme["muted"]}" d="{ICON_REPO}"/>',
        '  <text x="42" y="31" class="eyebrow">Abolfazlrwm / <tspan class="eyebrow-strong">Nasim</tspan></text>',
        f'  <text x="{width - 24}" y="31" text-anchor="end" class="eyebrow">poetry module</text>',
        '  <text x="24" y="60" class="title">Hafez, couplet of the day</text>',
        f'  <text x="{width - 24}" y="60" direction="rtl" class="title fa">فال روز</text>',
        f'  <line x1="24" y1="76" x2="{width - 24}" y2="76" stroke="{theme["border"]}"/>',
        f'  <text x="{width / 2}" y="118" text-anchor="middle" direction="rtl" class="verse fa">{esc(first)}</text>',
        f'  <text x="{width / 2}" y="154" text-anchor="middle" direction="rtl" class="verse fa">{esc(second)}</text>',
        f'  <text x="{width / 2}" y="186" text-anchor="middle" direction="rtl" class="ref fa">{esc(reference)}</text>',
        f'  <line x1="24" y1="210" x2="{width - 24}" y2="210" stroke="{theme["border"]}"/>',
        '  <text x="24" y="232" class="note">Offline Hafez dataset in Nasim: 495 ghazals, 4,192 couplets</text>',
        f'  <text x="{width - 24}" y="232" text-anchor="end" class="note">public domain text</text>',
    ]
    style = (
        f"    .eyebrow {{ font: 12px {MONO}; fill: {theme['muted']}; }}\n"
        f"    .eyebrow-strong {{ fill: {theme['accent']}; font-weight: 700; }}\n"
        f"    .verse {{ font-size: 19px; fill: {theme['title']}; }}\n"
        f"    .ref {{ font-size: 12.5px; fill: {theme['muted']}; }}"
    )
    return themed_frame(width, height, theme, f"Hafez couplet of the day from the Nasim project: {first} / {second}", "\n".join(parts), style)


# --------------------------------------------------------------------------- main


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default=str(ROOT / "profile.json"))
    parser.add_argument("--art", default=str(ROOT / "assets" / "astronaut.json"))
    parser.add_argument("--out", default="dist")
    args = parser.parse_args()

    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    art = json.loads(Path(args.art).read_text(encoding="utf-8"))
    today = dt.datetime.now(dt.timezone.utc).date()
    data = summarize(fetch_user(config["user"], os.environ["GITHUB_TOKEN"]), config["user"], today)
    couplet = couplet_of_the_day(today)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "neofetch.svg").write_text(neofetch_card(config["neofetch"], data, art, today), encoding="utf-8")
    for theme_name, theme in THEMES.items():
        (out / f"languages-{theme_name}.svg").write_text(languages_card(data, theme), encoding="utf-8")
        (out / f"hafez-{theme_name}.svg").write_text(hafez_card(couplet, theme, today), encoding="utf-8")
        for project in config["featured"]:
            repo = data["repos"].get(project["repo"])
            if repo is None:
                print(f"warning: featured repository {project['repo']} not found")
            for lang in ("en", "fa"):
                path = out / f"card-{project['repo']}-{lang}-{theme_name}.svg"
                path.write_text(project_card(project, repo, theme, lang), encoding="utf-8")

    summary = {key: value for key, value in data.items() if key not in {"languages", "repos", "created"}}
    summary["languages"] = [name for name, _ in data["languages"][:6]]
    summary["uptime"] = uptime(data["created"], today)
    summary["hafez"] = f"ghazal {couplet[2]}, couplet {couplet[3]}"
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
