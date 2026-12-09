#!/usr/bin/env python3
"""Build a single-file web version of the book from book/manuscript/*.md.

Usage, from the repository root:

    python3 book/web-version/build.py

Writes book/web-version/index.html. No third-party packages needed. The
Markdown parser below covers only what the manuscript uses: headings,
paragraphs, bold, italics, inline code, fenced code, tables, block quotes,
and (nested) bulleted and numbered lists.
"""

from __future__ import annotations

import base64
import glob
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
MANUSCRIPT = os.path.join(HERE, "..", "manuscript")
OUTPUT = os.path.join(HERE, "index.html")
# A compressed copy of ../images/cover.png, embedded in the page as base64. Remake it with:
#   sips -s format jpeg -s formatOptions 72 book/images/cover.png --out book/images/cover-web.jpg
COVER = os.path.join(HERE, "..", "images", "cover-web.jpg")

TITLE = "T.R.U.E. Code"
SUBTITLE = "Thoughtful · Reliable · Understandable · Evaluated"
AUTHOR = "Darren Jones"


# ---------------------------------------------------------------- inline


def slugify(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text).lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def smart_quotes(text: str) -> str:
    out = []
    for i, ch in enumerate(text):
        prev = text[i - 1] if i else ""
        opening = prev == "" or prev.isspace() or prev in "([{>/"
        if ch == '"':
            out.append("\u201c" if opening else "\u201d")
        elif ch == "'":
            out.append("\u2018" if opening else "\u2019")
        else:
            out.append(ch)
    return "".join(out)


def inline(text: str) -> str:
    codes: list[str] = []

    def stash(m: re.Match) -> str:
        codes.append(f"<code>{html.escape(m.group(1), quote=False)}</code>")
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", stash, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    text = smart_quotes(text)
    return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], text)


def split_row(line: str) -> list[str]:
    line = line.strip().strip("|")
    cells, cur, in_code = [], "", False
    for ch in line:
        if ch == "`":
            in_code = not in_code
        if ch == "|" and not in_code:
            cells.append(cur.strip())
            cur = ""
        else:
            cur += ch
    cells.append(cur.strip())
    return cells


# ---------------------------------------------------------------- blocks

LIST_RE = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")
CAPTION_RE = re.compile(r"^\*Listing [\d.]+ · .*\*$")


def render_list(items: list[tuple[int, bool, str]]) -> str:
    """items: (indent, ordered, text). Builds nested lists by indentation."""
    out: list[str] = []
    stack: list[tuple[int, str]] = []
    for indent, ordered, text in items:
        tag = "ol" if ordered else "ul"
        if stack and indent > stack[-1][0]:
            out.append(f"<{tag}>")
            stack.append((indent, tag))
        else:
            while stack and indent < stack[-1][0]:
                out.append(f"</li></{stack.pop()[1]}>")
            if stack:
                out.append("</li>")
            else:
                out.append(f"<{tag}>")
                stack.append((indent, tag))
        out.append(f"<li>{inline(text)}")
    while stack:
        out.append(f"</li></{stack.pop()[1]}>")
    return "".join(out)


def render_code(lang: str, code: str, caption: str | None) -> str:
    label = f'<span class="lang">{html.escape(lang)}</span>' if lang else ""
    pre = f'<pre>{label}<code>{html.escape(code, quote=False)}</code></pre>'
    if caption:
        return f'<figure class="listing"><figcaption>{inline(caption)}</figcaption>{pre}</figure>'
    return f'<figure class="listing">{pre}</figure>'


def render_markdown(md: str, prefix: str, headings: list[tuple[int, str, str]]) -> str:
    lines = md.split("\n")
    out: list[str] = []
    para: list[str] = []
    pending_caption: str | None = None
    used_ids: set[str] = set()
    i = 0

    def flush_para() -> None:
        nonlocal pending_caption
        if not para:
            return
        text = " ".join(s.strip() for s in para)
        para.clear()
        if CAPTION_RE.match(text):
            pending_caption = text[1:-1]
            return
        if text.startswith("**The question it owns:**"):
            body = text[len("**The question it owns:**"):].strip()
            out.append(
                '<p class="owns"><span class="owns-label">The question it owns</span>'
                f"{inline(body)}</p>"
            )
            return
        out.append(f"<p>{inline(text)}</p>")

    def flush_caption() -> None:
        nonlocal pending_caption
        if pending_caption is not None:
            out.append(f'<p class="caption">{inline(pending_caption)}</p>')
            pending_caption = None

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            flush_para()
            lang = stripped[3:].strip()
            i += 1
            body = []
            while i < len(lines) and lines[i].strip() != "```":
                body.append(lines[i])
                i += 1
            out.append(render_code(lang, "\n".join(body), pending_caption))
            pending_caption = None
            i += 1
            continue

        if not stripped:
            flush_para()
            i += 1
            continue

        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            flush_caption()
            level = len(m.group(1))
            text = m.group(2)
            if level == 1:
                i += 1
                continue  # chapter titles are rendered by the caller
            base = f"{prefix}-{slugify(inline(text))}"
            hid, n = base, 2
            while hid in used_ids:
                hid, n = f"{base}-{n}", n + 1
            used_ids.add(hid)
            headings.append((level, hid, inline(text)))
            cls = ' class="carry"' if text.strip().lower() == "questions to carry" else ""
            out.append(f'<h{level} id="{hid}"{cls}>{inline(text)}</h{level}>')
            i += 1
            continue

        if stripped.startswith("|"):
            flush_caption()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            head, body = rows[0], [r for r in rows[1:] if not all(re.fullmatch(r":?-+:?", c) for c in r)]
            t = ["<div class=\"table-wrap\"><table><thead><tr>"]
            t += [f"<th>{inline(c)}</th>" for c in head]
            t.append("</tr></thead><tbody>")
            for r in body:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
            continue

        if stripped.startswith(">"):
            flush_caption()
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip()[1:].strip())
                i += 1
            out.append(f'<blockquote class="epigraph"><p>{inline(" ".join(quote))}</p></blockquote>')
            continue

        if LIST_RE.match(line):
            flush_caption()
            items = []
            while i < len(lines) and (m := LIST_RE.match(lines[i])):
                items.append((len(m.group(1)), m.group(2)[0].isdigit(), m.group(3)))
                i += 1
            out.append(render_list(items))
            continue

        # Plain paragraph text. Keep collecting until a blank line or a block.
        flush_caption()
        para.append(line)
        i += 1
        while i < len(lines):
            nxt = lines[i]
            s = nxt.strip()
            if not s or s.startswith(("```", "#", "|", ">")) or LIST_RE.match(nxt):
                break
            para.append(nxt)
            i += 1
        flush_para()

    flush_para()
    flush_caption()
    return "\n".join(out)


# ---------------------------------------------------------------- chapters


def split_title(h1: str) -> tuple[str, str]:
    m = re.match(r"^((?:Chapter \d+)|(?:Appendix [A-Z])):\s*(.*)$", h1)
    if m:
        return m.group(1), m.group(2)
    return "", h1


def load_chapters() -> list[dict]:
    chapters = []
    for path in sorted(glob.glob(os.path.join(MANUSCRIPT, "*.md"))):
        if os.path.basename(path) in ("appendix-a-seven-true-boards.md", "appendix-b-about-the-examples.md"):
            continue
        md = open(path, encoding="utf-8").read()
        h1 = re.search(r"^#\s+(.*)$", md, re.M).group(1).strip()
        label, title = split_title(h1)
        slug = re.sub(r"\.md$", "", os.path.basename(path))
        slug = re.sub(r"^\d+-", "", slug)
        headings: list[tuple[int, str, str]] = []
        body = render_markdown(md, slug, headings)
        words = len(re.findall(r"\w+", re.sub(r"```.*?```", "", md, flags=re.S)))
        chapters.append(
            dict(id=slug, label=label, title=title, body=body, headings=headings, words=words)
        )
    return chapters


def short_label(ch: dict) -> str:
    if ch["label"].startswith("Chapter"):
        return ch["label"].split()[1]
    if ch["label"].startswith("Appendix"):
        return ch["label"].split()[1]
    return ""


def build() -> str:
    chapters = load_chapters()
    total_words = sum(c["words"] for c in chapters)

    nav = []
    for c in chapters:
        num = short_label(c)
        num_html = f'<span class="num">{num}</span>' if num else '<span class="num"></span>'
        nav.append(f'<li><a href="#{c["id"]}">{num_html}<span>{inline(c["title"])}</span></a></li>')

    contents = []
    for c in chapters:
        subs = "".join(
            f'<li><a href="#{hid}">{text}</a></li>' for level, hid, text in c["headings"] if level == 2
        )
        label = f'<span class="toc-label">{c["label"]}</span>' if c["label"] else ""
        contents.append(
            f'<li>{label}<a class="toc-title" href="#{c["id"]}">{inline(c["title"])}</a>'
            f'<span class="toc-time">{max(1, round(c["words"] / 230))} min</span>'
            + (f"<ul>{subs}</ul>" if subs else "")
            + "</li>"
        )

    sections = []
    for idx, c in enumerate(chapters):
        prev_c = chapters[idx - 1] if idx > 0 else None
        next_c = chapters[idx + 1] if idx + 1 < len(chapters) else None
        pager = ['<nav class="pager">']
        if prev_c:
            pager.append(
                f'<a class="prev" href="#{prev_c["id"]}"><small>Previous</small>{inline(prev_c["title"])}</a>'
            )
        else:
            pager.append('<a class="prev" href="#contents"><small>Back to</small>Contents</a>')
        if next_c:
            pager.append(
                f'<a class="next" href="#{next_c["id"]}"><small>Next</small>{inline(next_c["title"])}</a>'
            )
        pager.append("</nav>")
        eyebrow = f'<p class="eyebrow">{c["label"]}</p>' if c["label"] else ""
        sections.append(
            f'<section class="chapter" id="{c["id"]}">'
            f'<header class="chapter-head">{eyebrow}<h1>{inline(c["title"])}</h1>'
            f'<p class="meta">{max(1, round(c["words"] / 230))} minute read</p></header>'
            f'{c["body"]}{"".join(pager)}</section>'
        )

    with open(COVER, "rb") as f:
        cover_src = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("ascii")

    return TEMPLATE.format(
        cover_src=cover_src,
        title=html.escape(TITLE),
        subtitle=html.escape(SUBTITLE),
        author=html.escape(AUTHOR),
        nav="".join(nav),
        contents="".join(contents),
        sections="\n".join(sections),
        words=f"{round(total_words, -3):,}",
        chapters=len(chapters),
        css=CSS,
    )


# ---------------------------------------------------------------- template

CSS = r"""
:root {
  --paper: #fbfaf7;
  --panel: #f3f1ec;
  --ink: #26292e;
  --muted: #646a73;
  --rule: #e2ded5;
  --navy: #1f3a5f;
  --navy-soft: #2f5480;
  --brass: #a8834a;
  --brass-soft: #f4ecdf;
  --code-bg: #f5f3ee;
  --serif: "Charter", "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif;
  --sans: "Avenir Next", "Segoe UI", "Helvetica Neue", Helvetica, Arial, sans-serif;
  --mono: "SF Mono", "JetBrains Mono", Menlo, Consolas, "Liberation Mono", monospace;
  --sidebar: 17rem;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; scroll-padding-top: 1.5rem; }
body {
  margin: 0;
  background: var(--paper);
  color: var(--ink);
  font-family: var(--serif);
  font-size: 1.125rem;
  line-height: 1.7;
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
}
a { color: var(--navy-soft); text-decoration-color: rgba(47, 84, 128, .35); text-underline-offset: .18em; }
a:hover { color: var(--navy); text-decoration-color: currentColor; }

/* ---------- sidebar ---------- */
.sidebar {
  position: fixed; inset: 0 auto 0 0; width: var(--sidebar);
  background: var(--navy); color: #dfe6ef;
  font-family: var(--sans); font-size: .9rem;
  padding: 2rem 1.25rem; overflow-y: auto;
}
.sidebar .brand { display: block; color: #fff; text-decoration: none; margin-bottom: 1.75rem; }
.sidebar .brand strong { display: block; font-size: 1.25rem; letter-spacing: .04em; color: #fff; }
.sidebar .brand span { display: block; font-size: .75rem; color: #a9b8cb; margin-top: .25rem; letter-spacing: .02em; }
.sidebar ol { list-style: none; margin: 0; padding: 0; }
.sidebar li a {
  display: flex; gap: .65rem; align-items: baseline;
  color: #dfe6ef; text-decoration: none;
  padding: .45rem .6rem; border-radius: 6px; line-height: 1.35;
}
.sidebar li a:hover { background: rgba(255, 255, 255, .08); color: #fff; }
.sidebar .num { flex: 0 0 1.3rem; color: var(--brass); font-weight: 600; font-variant-numeric: tabular-nums; }
.sidebar .foot { margin-top: 2rem; padding-top: 1rem; border-top: 1px solid rgba(255,255,255,.12); font-size: .75rem; color: #a9b8cb; }

/* ---------- main column ---------- */
main { margin-left: var(--sidebar); }
.wrap { max-width: 44rem; margin: 0 auto; padding: 0 2rem; }

.visually-hidden {
  position: absolute; width: 1px; height: 1px; overflow: hidden;
  clip: rect(0 0 0 0); clip-path: inset(50%); white-space: nowrap;
}
.cover {
  min-height: 100vh; display: flex; flex-direction: column; justify-content: center;
  padding: 3rem 0; border-bottom: 1px solid var(--rule);
}
.cover-art {
  display: block; width: 100%; max-width: min(40rem, 78vh); height: auto; margin: 0 auto;
  border-radius: 4px; box-shadow: 0 1px 2px rgba(31, 58, 95, .12), 0 18px 40px -12px rgba(31, 58, 95, .35);
}
.cover-foot {
  display: flex; justify-content: space-between; align-items: center; gap: 1rem;
  width: 100%; max-width: min(40rem, 78vh); margin: 1.75rem auto 0;
}
.cover .byline { font-family: var(--sans); font-size: .78rem; margin: 0; text-transform: uppercase; letter-spacing: .16em; color: var(--brass); font-weight: 600; }
.cover .byline small { display: block; color: var(--muted); font-size: .85rem; margin-top: .25rem; text-transform: none; letter-spacing: 0; font-weight: 400; }
.cover .start {
  font-family: var(--sans); font-size: .95rem; font-weight: 600;
  background: var(--navy); color: #fff; text-decoration: none; padding: .75rem 1.4rem; border-radius: 6px;
}
.cover .start:hover { background: var(--navy-soft); color: #fff; }

.contents { padding: 5rem 0 4rem; border-bottom: 1px solid var(--rule); }
.contents h2 { margin-top: 0; }
.contents > ol { list-style: none; padding: 0; margin: 0; }
.contents > ol > li { padding: 1.1rem 0; border-top: 1px solid var(--rule); display: grid; grid-template-columns: 1fr auto; column-gap: 1rem; }
.contents .toc-label { grid-column: 1 / -1; font-family: var(--sans); font-size: .72rem; letter-spacing: .14em; text-transform: uppercase; color: var(--brass); font-weight: 600; }
.contents .toc-title { font-family: var(--sans); font-size: 1.15rem; font-weight: 600; color: var(--navy); text-decoration: none; }
.contents .toc-title:hover { text-decoration: underline; }
.contents .toc-time { font-family: var(--sans); font-size: .8rem; color: var(--muted); align-self: center; }
.contents ul { grid-column: 1 / -1; list-style: none; padding: 0; margin: .4rem 0 0; display: flex; flex-wrap: wrap; gap: .15rem 1.1rem; font-family: var(--sans); font-size: .85rem; }
.contents ul a { color: var(--muted); text-decoration: none; }
.contents ul a:hover { color: var(--navy); text-decoration: underline; }

/* ---------- chapters ---------- */
.chapter { padding: 5rem 0 3rem; border-bottom: 1px solid var(--rule); }
.chapter-head { margin-bottom: 2.5rem; }
.eyebrow { font-family: var(--sans); text-transform: uppercase; letter-spacing: .16em; font-size: .78rem; font-weight: 600; color: var(--brass); margin: 0 0 .5rem; }
.chapter-head h1 { font-family: var(--sans); font-size: clamp(2rem, 4.5vw, 2.75rem); line-height: 1.15; color: var(--navy); margin: 0; letter-spacing: -.005em; }
.chapter-head .meta { font-family: var(--sans); font-size: .82rem; color: var(--muted); margin: .75rem 0 0; }

h2, h3 { font-family: var(--sans); color: var(--navy); line-height: 1.3; }
h2 { font-size: 1.5rem; margin: 3rem 0 1rem; padding-bottom: .4rem; border-bottom: 1px solid var(--rule); }
h3 { font-size: 1.15rem; margin: 2.25rem 0 .75rem; }
h2 code, h3 code { font-size: .9em; }
p { margin: 0 0 1.2rem; }
strong { color: #1d2024; }
ul, ol { padding-left: 1.4rem; margin: 0 0 1.4rem; }
li { margin: .35rem 0; }
li > ul, li > ol { margin: .35rem 0 0; }
li::marker { color: var(--brass); }

code {
  font-family: var(--mono); font-size: .84em;
  background: #efece5; color: #3a3226;
  padding: .12em .38em; border-radius: 4px;
  overflow-wrap: break-word;
}

.epigraph {
  margin: 0 0 1.5rem; padding: 1.25rem 1.5rem;
  border-left: 4px solid var(--brass); background: var(--brass-soft);
  border-radius: 0 8px 8px 0;
}
.epigraph p { margin: 0; font-size: 1.25rem; font-style: italic; line-height: 1.55; color: #3b3326; }

.owns {
  font-family: var(--sans); font-size: 1rem; margin: 0 0 2rem;
  padding: .9rem 1.2rem; border: 1px solid var(--rule); border-radius: 8px; background: #fff;
}
.owns-label { display: block; font-size: .7rem; text-transform: uppercase; letter-spacing: .14em; font-weight: 700; color: var(--muted); margin-bottom: .2rem; }
.owns em { font-style: normal; font-weight: 600; color: var(--navy); }

.listing { margin: 1.75rem 0 1.9rem; }
.listing figcaption, p.caption { font-family: var(--sans); font-size: .82rem; color: var(--muted); margin: 0 0 .45rem; }
.listing figcaption em { font-style: normal; }
.listing figcaption code { background: none; padding: 0; color: var(--navy-soft); }
pre {
  position: relative; margin: 0;
  background: var(--code-bg); border: 1px solid var(--rule); border-left: 3px solid var(--navy-soft);
  border-radius: 6px; padding: 1.6rem 1.25rem 1.1rem; overflow-x: auto;
  font-size: .86rem; line-height: 1.6; tab-size: 4;
}
pre code { background: none; padding: 0; font-size: inherit; color: #2a2d33; }
pre .lang {
  position: absolute; top: .4rem; right: .6rem;
  font-family: var(--sans); font-size: .65rem; text-transform: uppercase; letter-spacing: .1em; color: #9a9286;
}

.table-wrap { overflow-x: auto; margin: 1.5rem 0 1.9rem; border: 1px solid var(--rule); border-radius: 8px; background: #fff; }
table { border-collapse: collapse; width: 100%; font-family: var(--sans); font-size: .88rem; line-height: 1.5; }
th, td { text-align: left; vertical-align: top; padding: .6rem .85rem; border-bottom: 1px solid var(--rule); }
th { background: var(--panel); color: var(--navy); font-weight: 600; }
tbody tr:last-child td { border-bottom: 0; }
tbody tr:nth-child(even) td { background: #fcfbf9; }
td code { font-size: .82em; overflow-wrap: anywhere; }

h2.carry { border-bottom: 0; margin-bottom: 0; padding: 1.1rem 1.4rem .25rem; background: var(--navy); color: #fff; border-radius: 8px 8px 0 0; font-size: 1.15rem; }
h2.carry + ul { list-style: none; margin: 0 0 2rem; padding: .5rem 1.4rem 1.2rem; background: var(--navy); color: #e8edf4; border-radius: 0 0 8px 8px; font-family: var(--sans); font-size: 1rem; }
h2.carry + ul li { padding-left: 1.5rem; position: relative; }
h2.carry + ul li::before { content: "?"; position: absolute; left: 0; color: var(--brass); font-weight: 700; }
h2.carry + ul em { color: #fff; }
h2.carry + ul code { background: rgba(255,255,255,.12); color: #fff; }

.pager { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-top: 3.5rem; font-family: var(--sans); }
.pager a { display: block; padding: .9rem 1.1rem; border: 1px solid var(--rule); border-radius: 8px; text-decoration: none; color: var(--navy); font-weight: 600; background: #fff; }
.pager a:hover { border-color: var(--navy-soft); }
.pager small { display: block; font-weight: 400; font-size: .75rem; color: var(--muted); text-transform: uppercase; letter-spacing: .1em; }
.pager .next { grid-column: 2; text-align: right; }

.colophon { padding: 3rem 0 4rem; font-family: var(--sans); font-size: .85rem; color: var(--muted); text-align: center; }

/* ---------- small screens ---------- */
.mobile-bar { display: none; }
@media (max-width: 960px) {
  .sidebar { display: none; }
  main { margin-left: 0; }
  .mobile-bar {
    display: flex; justify-content: space-between; align-items: center;
    position: sticky; top: 0; z-index: 10;
    background: var(--navy); color: #fff; font-family: var(--sans); font-size: .9rem;
    padding: .7rem 1.25rem;
  }
  .mobile-bar a { color: #fff; text-decoration: none; font-weight: 600; }
  html { scroll-padding-top: 3.5rem; }
  body { font-size: 1.05rem; }
  .wrap { padding: 0 1.25rem; }
  .chapter { padding-top: 3.5rem; }
  .pager { grid-template-columns: 1fr; }
  .pager .next { grid-column: 1; }
}

/* ---------- print ---------- */
@media print {
  .sidebar, .mobile-bar, .pager, .cover .start { display: none; }
  main { margin-left: 0; }
  body { background: #fff; font-size: 11pt; }
  .cover { min-height: auto; padding: 10vh 0 0; }
  .cover-art { box-shadow: none; max-width: 100%; }
  .cover-foot { display: none; }
  .chapter, .contents { break-before: page; border: 0; padding-top: 0; }
  pre, .table-wrap, .listing, .epigraph { break-inside: avoid; }
  h2, h3 { break-after: avoid; }
  h2.carry, h2.carry + ul { background: none; color: inherit; border: 1px solid var(--rule); }
  a { color: inherit; text-decoration: none; }
}
"""

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="author" content="{author}">
<meta name="description" content="{title}: {subtitle}">
<title>{title}</title>
<style>{css}</style>
</head>
<body>
<aside class="sidebar" aria-label="Chapters">
  <a class="brand" href="#top"><strong>{title}</strong><span>{subtitle}</span></a>
  <ol>{nav}</ol>
  <p class="foot">Draft edition · about {words} words</p>
</aside>
<main id="top">
  <div class="mobile-bar"><a href="#top">{title}</a><a href="#contents">Contents</a></div>
  <div class="wrap">
    <header class="cover">
      <h1 class="visually-hidden">{title}: {subtitle}, by {author}</h1>
      <img class="cover-art" src="{cover_src}" width="1024" height="1024"
        alt="Book cover: {title}. {subtitle}. By {author}. A watercolor of a stack of warped lumber on sawhorses in a pine clearing, with one straight board on top catching the sunlight.">
      <div class="cover-foot">
        <p class="byline">Draft edition<small>About {words} words</small></p>
        <a class="start" href="#contents">Start reading</a>
      </div>
    </header>
    <section class="contents" id="contents">
      <h2>Contents</h2>
      <ol>{contents}</ol>
    </section>
{sections}
    <footer class="colophon">{title} · {author}<br>© 2026 {author}. Licensed under the Apache License, Version 2.0.</footer>
  </div>
</main>
</body>
</html>
"""


if __name__ == "__main__":
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(build())
    print("wrote", os.path.relpath(OUTPUT))
