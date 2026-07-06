# -*- coding: utf-8 -*-
"""Build the interactive single-file HTML edition of The Confident Coach.

Usage: python3 build_html.py   ->  dist/The_Confident_Coach_v3.html

Everything is inlined (CSS + JS, no external requests). Features:
sticky sidebar TOC, live search across prompts, one-tap copy button on
every prompt, dark mode toggle, print-friendly CSS.
"""
import html
import os
import re

import content

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist",
                   "The_Confident_Coach_v3.html")
NUMBERS = content.prompt_numbers()


def esc(text, allow_markup=False):
    text = content.resolve_refs(text, NUMBERS)
    text = html.escape(text, quote=False)
    if allow_markup:
        for tag in ("b", "i"):
            text = text.replace("&lt;%s&gt;" % tag, "<%s>" % tag)
            text = text.replace("&lt;/%s&gt;" % tag, "</%s>" % tag)
        text = text.replace("&lt;br/&gt;", "<br>")
    return text


_SMALL = {"a", "an", "and", "for", "in", "of", "on", "or", "the", "to", "up", "with"}


def titlecase(text):
    words = []
    for i, w in enumerate(text.split()):
        lw = w.lower()
        if lw == "ai":
            words.append("AI")
        elif i > 0 and lw in _SMALL:
            words.append(lw)
        else:
            words.append(lw[:1].upper() + lw[1:])
    return " ".join(words)


def render_blocks(blocks):
    out = []
    for kind, data in blocks:
        if kind == "p":
            out.append("<p>%s</p>" % esc(data, allow_markup=True))
        elif kind == "h":
            out.append("<h3>%s</h3>" % esc(data))
        elif kind == "b":
            items = []
            for lead, rest in data:
                if lead:
                    items.append("<li><b>%s</b> %s</li>" % (esc(lead), esc(rest)))
                else:
                    items.append("<li>%s</li>" % esc(rest))
            out.append("<ul>%s</ul>" % "".join(items))
        elif kind == "box":
            out.append(copy_block(data, "starter-template"))
        elif kind == "tip":
            out.append('<div class="tip"><b>COACH TIP:</b> %s</div>' % esc(data))
        elif kind == "qa":
            for q, a in data:
                out.append('<p class="qa-q">%s</p><p class="qa-a">%s</p>' % (esc(q), esc(a)))
    return "\n".join(out)


def copy_block(text, block_id):
    """A prompt box with a copy button. The raw text lives in a template tag
    so copying preserves exact line breaks."""
    resolved = content.resolve_refs(text, NUMBERS)
    return (
        '<div class="promptbox">'
        '<button class="copybtn" data-target="%s" type="button">Copy</button>'
        '<pre>%s</pre>'
        '<template id="%s">%s</template>'
        '</div>' % (block_id, html.escape(resolved), block_id, html.escape(resolved))
    )


def build():
    m = content.META
    parts_nav = []
    parts_html = []

    front_nav = []
    front_html = []
    for sec in content.FRONT:
        sid = "front-" + sec["id"]
        front_nav.append('<a href="#%s">%s</a>' % (sid, esc(titlecase(sec["title"]))))
        front_html.append(
            '<section class="front" id="%s"><div class="kicker">FRONT MATTER</div>'
            '<h2>%s</h2>%s</section>'
            % (sid, esc(sec["title"]), render_blocks(sec["blocks"]))
        )

    for part in content.PARTS:
        pid = "part-" + part["numeral"]
        nav_items = []
        prompt_cards = []
        for n, _part, prompt in content.numbered_prompts():
            if _part is not part:
                continue
            anchor = "prompt-" + prompt["id"]
            new_badge = ' <span class="new">NEW</span>' if prompt.get("new_in_v3") else ""
            nav_items.append('<a href="#%s">%d. %s%s</a>' % (anchor, n, esc(prompt["title"]), new_badge))
            why = "".join("<p>%s</p>" % esc(p) for p in prompt["why"])
            iterate = "".join(
                '<p><b>%s:</b> &ldquo;%s&rdquo;</p>' % (esc(lead), esc(line))
                for lead, line in prompt["iterate"]
            )
            prompt_cards.append(
                '<article class="prompt" id="%s" data-search="%s">'
                '<h2><span class="pnum">%d.</span> %s%s</h2>'
                '<p class="usecase"><b>Use Case:</b> %s</p>'
                '<h3>Why This Matters</h3>%s'
                '<h3>The Prompt</h3>%s'
                '<h3>What Good Output Looks Like</h3><div class="good">%s</div>'
                '<h3>How to Iterate</h3>%s'
                '<div class="tip"><b>COACH TIP:</b> %s</div>'
                '</article>'
                % (
                    anchor,
                    html.escape(" ".join([prompt["title"], prompt["use_case"],
                                          " ".join(prompt["why"]), prompt["prompt"]]).lower(), quote=True),
                    n, esc(prompt["title"]), new_badge,
                    esc(prompt["use_case"]),
                    why,
                    copy_block(prompt["prompt"], "tpl-" + prompt["id"]),
                    esc(prompt["good"]),
                    iterate,
                    esc(prompt["tip"]),
                )
            )
        parts_nav.append(
            '<details open><summary>Part %s · %s</summary>%s</details>'
            % (part["numeral"], esc(titlecase(part["title"])), "".join(nav_items))
        )
        parts_html.append(
            '<section class="part" id="%s"><div class="kicker">PART %s</div>'
            '<h2>%s</h2><p class="tagline">%s</p></section>%s'
            % (pid, part["numeral"], esc(part["title"]), esc(part["tagline"]),
               "".join(prompt_cards))
        )

    qr_rows = []
    for category, items in content.QUICK_REF:
        lis = "".join(
            '<li><a href="#prompt-%s">%s <span class="arrow">&rarr;</span> <b>%d</b></a></li>'
            % (pid, esc(label), NUMBERS[pid]) for label, pid in items
        )
        qr_rows.append('<div class="qr-cat"><h4>%s</h4><ul>%s</ul></div>' % (esc(category), lis))

    closing_lines = "".join(
        "<p>%s</p>" % esc(line) if line else '<div class="gap"></div>'
        for line in content.CLOSING["lines"]
    )

    page = HTML_SHELL.format(
        title="%s v%s" % (m["title"], m["version"]),
        cover_title=" ".join(m["cover_title"]).title(),
        subtitle=esc(m["subtitle"]),
        version=m["version"],
        edition=m["edition"],
        year=m["year"],
        company=m["company"],
        brand="%s. %s." % (m["brand_line1"], m["brand_line2"]),
        site_url=m["site_url"],
        brand_url=m["url"],
        license_note=m["license_note"],
        front_nav="".join(front_nav),
        parts_nav="".join(parts_nav),
        front_html="".join(front_html),
        parts_html="".join(parts_html),
        quick_ref="".join(qr_rows),
        closing_title=esc(content.CLOSING["title"]),
        closing_lines=closing_lines,
        closing_big=esc(content.CLOSING["big_line"]),
    )
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        f.write(page)
    print("built:", OUT, "(%.0f KB)" % (os.path.getsize(OUT) / 1024))


HTML_SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
:root {{
  --bg: #ffffff; --ink: #1c1c1c; --muted: #5a5a5a; --accent: #c8102e;
  --card: #f6f6f6; --edge: #dddddd; --tipbg: #fdf3e0; --tipedge: #e0a422;
  --goodbg: #eef4ee; --goodedge: #9ab89a; --navbg: #f2f2f2;
}}
[data-theme="dark"] {{
  --bg: #14161a; --ink: #e8e8e8; --muted: #a5a5a5; --accent: #ff5a70;
  --card: #1e2127; --edge: #33373f; --tipbg: #2a2416; --tipedge: #8a6a1e;
  --goodbg: #1a2620; --goodedge: #3f5f47; --navbg: #191c21;
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font: 16px/1.6 -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
       background: var(--bg); color: var(--ink); }}
a {{ color: inherit; }}
.layout {{ display: flex; min-height: 100vh; }}
nav {{ width: 300px; flex: none; background: var(--navbg); border-right: 1px solid var(--edge);
      padding: 16px; position: sticky; top: 0; height: 100vh; overflow-y: auto; }}
nav .brand {{ font-weight: 800; letter-spacing: .3px; margin-bottom: 2px; }}
nav .vers {{ color: var(--muted); font-size: 12px; margin-bottom: 12px; }}
nav a {{ display: block; padding: 3px 6px; font-size: 13.5px; text-decoration: none;
        border-radius: 5px; color: var(--ink); }}
nav a:hover {{ background: var(--card); }}
nav details {{ margin: 4px 0; }}
nav summary {{ cursor: pointer; font-weight: 700; font-size: 12.5px; color: var(--accent);
              padding: 4px 2px; text-transform: uppercase; letter-spacing: .4px; }}
nav .fm {{ margin-bottom: 8px; }}
main {{ flex: 1; min-width: 0; padding: 32px clamp(18px, 6vw, 80px) 80px; max-width: 900px; }}
.kicker {{ color: var(--accent); font-weight: 800; font-size: 13px; letter-spacing: 1px; }}
h1 {{ font-size: 40px; line-height: 1.15; margin: .2em 0; }}
h2 {{ font-size: 26px; margin: 1.4em 0 .4em; }}
h3 {{ font-size: 15px; text-transform: uppercase; letter-spacing: .5px; margin: 1.6em 0 .5em; }}
.subtitle {{ color: var(--muted); font-size: 18px; }}
.usecase {{ color: var(--muted); }}
.tagline {{ color: var(--muted); font-size: 17px; margin-top: -6px; }}
.pnum {{ color: var(--accent); }}
.new {{ background: var(--accent); color: #fff; font-size: 10px; font-weight: 800;
       border-radius: 4px; padding: 2px 6px; vertical-align: middle; letter-spacing: .5px; }}
section.part {{ margin-top: 64px; border-top: 3px solid var(--accent); padding-top: 18px; }}
article.prompt {{ border: 1px solid var(--edge); border-radius: 12px; padding: 22px 26px;
                 margin: 26px 0; background: var(--bg); }}
.promptbox {{ position: relative; background: var(--card); border: 1px solid var(--edge);
             border-radius: 8px; }}
.promptbox pre {{ margin: 0; padding: 16px 18px; white-space: pre-wrap; word-wrap: break-word;
                 font: 13px/1.5 ui-monospace, "SF Mono", Menlo, Consolas, monospace; }}
.copybtn {{ position: absolute; top: 10px; right: 10px; border: 1px solid var(--edge);
           background: var(--bg); color: var(--ink); border-radius: 6px; padding: 5px 12px;
           font-size: 12.5px; font-weight: 700; cursor: pointer; }}
.copybtn:hover {{ border-color: var(--accent); color: var(--accent); }}
.tip {{ background: var(--tipbg); border: 1px solid var(--tipedge); border-radius: 8px;
       padding: 12px 16px; margin-top: 18px; font-size: 14.5px; }}
.good {{ background: var(--goodbg); border: 1px solid var(--goodedge); border-radius: 8px;
        padding: 12px 16px; font-size: 14.5px; }}
.qa-q {{ font-weight: 700; margin-bottom: 2px; }}
.qa-a {{ margin-top: 0; color: var(--muted); }}
ul {{ padding-left: 22px; }}
li {{ margin: 5px 0; }}
.toolbar {{ position: sticky; top: 0; z-index: 5; background: var(--bg); padding: 10px 0 8px;
           display: flex; gap: 10px; border-bottom: 1px solid var(--edge); }}
#search {{ flex: 1; max-width: 420px; padding: 9px 14px; font-size: 15px; color: var(--ink);
          background: var(--card); border: 1px solid var(--edge); border-radius: 8px; }}
#theme {{ border: 1px solid var(--edge); background: var(--card); color: var(--ink);
         border-radius: 8px; padding: 8px 14px; cursor: pointer; font-size: 14px; }}
.count {{ align-self: center; color: var(--muted); font-size: 13px; }}
.qr {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 6px 26px; }}
.qr-cat h4 {{ color: var(--accent); margin: 14px 0 4px; text-transform: uppercase;
             font-size: 12.5px; letter-spacing: .5px; }}
.qr-cat ul {{ list-style: none; padding: 0; margin: 0; }}
.qr-cat a {{ text-decoration: none; font-size: 14px; }}
.qr-cat a:hover {{ color: var(--accent); }}
.arrow {{ color: var(--accent); }}
.closing {{ text-align: center; margin-top: 90px; }}
.closing .big {{ font-size: 26px; font-weight: 800; margin: 40px 0; }}
.gap {{ height: 14px; }}
footer {{ text-align: center; color: var(--muted); font-size: 13px; margin-top: 60px;
         border-top: 1px solid var(--edge); padding-top: 24px; }}
footer a {{ color: var(--accent); }}
.hidden {{ display: none !important; }}
#menu {{ display: none; }}
@media (max-width: 860px) {{
  nav {{ position: fixed; z-index: 10; transform: translateX(-100%); transition: transform .2s; }}
  nav.open {{ transform: none; }}
  #menu {{ display: inline-block; border: 1px solid var(--edge); background: var(--card);
          color: var(--ink); border-radius: 8px; padding: 8px 14px; cursor: pointer; }}
  h1 {{ font-size: 30px; }}
}}
@media print {{
  nav, .toolbar, .copybtn {{ display: none !important; }}
  article.prompt {{ break-inside: avoid-page; border: 1px solid #bbb; }}
  body {{ background: #fff; color: #000; }}
}}
</style>
</head>
<body>
<div class="layout">
<nav id="nav">
  <div class="brand">THE CONFIDENT COACH</div>
  <div class="vers">v{version} · {edition}</div>
  <div class="fm">{front_nav}</div>
  {parts_nav}
  <details open><summary>Back Matter</summary>
    <a href="#quick-ref">Quick Reference Card</a>
    <a href="#closing">Ready to Put This to Work</a>
  </details>
</nav>
<main>
<div class="toolbar">
  <button id="menu" type="button">☰ Contents</button>
  <input id="search" type="search" placeholder="Search prompts… (e.g. parent, timeout, tryouts)">
  <span class="count" id="count"></span>
  <button id="theme" type="button" title="Toggle dark mode">◐</button>
</div>

<header>
  <div class="kicker">VERSION {version} · {edition}</div>
  <h1>{cover_title}</h1>
  <p class="subtitle">{subtitle}</p>
  <p class="subtitle">{brand}</p>
</header>

{front_html}

{parts_html}

<section id="quick-ref">
  <div class="kicker">BACK MATTER</div>
  <h2>Quick Reference Card</h2>
  <p>Don&rsquo;t have time to scan the whole book? Here&rsquo;s the lookup. Find the situation. Use the prompt.</p>
  <div class="qr">{quick_ref}</div>
</section>

<section class="closing" id="closing">
  <h2>{closing_title}</h2>
  {closing_lines}
  <div class="big">{closing_big}</div>
</section>

<footer>
  <p><a href="https://kerrykeating.com">{site_url}</a> &nbsp;·&nbsp; <a href="https://k2layup.com">{brand_url}</a></p>
  <p>© {year} {company}. All rights reserved. {license_note}</p>
</footer>
</main>
</div>

<script>
(function () {{
  var root = document.documentElement;
  var saved = null;
  try {{ saved = localStorage.getItem('tcc-theme'); }} catch (e) {{}}
  if (saved) {{ root.setAttribute('data-theme', saved); }}
  else if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {{
    root.setAttribute('data-theme', 'dark');
  }}
  document.getElementById('theme').addEventListener('click', function () {{
    var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try {{ localStorage.setItem('tcc-theme', next); }} catch (e) {{}}
  }});

  document.getElementById('menu').addEventListener('click', function () {{
    document.getElementById('nav').classList.toggle('open');
  }});
  document.getElementById('nav').addEventListener('click', function (e) {{
    if (e.target.tagName === 'A') this.classList.remove('open');
  }});

  var prompts = Array.prototype.slice.call(document.querySelectorAll('article.prompt'));
  var parts = Array.prototype.slice.call(document.querySelectorAll('section.part'));
  var fronts = Array.prototype.slice.call(document.querySelectorAll('section.front'));
  var count = document.getElementById('count');
  document.getElementById('search').addEventListener('input', function () {{
    var q = this.value.trim().toLowerCase();
    if (!q) {{
      prompts.concat(parts, fronts).forEach(function (el) {{ el.classList.remove('hidden'); }});
      count.textContent = '';
      return;
    }}
    var shown = 0;
    fronts.forEach(function (el) {{ el.classList.add('hidden'); }});
    prompts.forEach(function (el) {{
      var hit = el.getAttribute('data-search').indexOf(q) !== -1;
      el.classList.toggle('hidden', !hit);
      if (hit) shown++;
    }});
    parts.forEach(function (el) {{ el.classList.add('hidden'); }});
    count.textContent = shown + ' of ' + prompts.length + ' prompts';
  }});

  function fallbackCopy(text) {{
    var ta = document.createElement('textarea');
    ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.select();
    try {{ document.execCommand('copy'); }} catch (e) {{}}
    document.body.removeChild(ta);
  }}
  document.body.addEventListener('click', function (e) {{
    var btn = e.target.closest ? e.target.closest('.copybtn') : null;
    if (!btn) return;
    var tpl = document.getElementById(btn.getAttribute('data-target'));
    var text = tpl ? tpl.innerHTML : '';
    var div = document.createElement('div'); div.innerHTML = text;
    text = div.textContent;
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      navigator.clipboard.writeText(text).catch(function () {{ fallbackCopy(text); }});
    }} else {{ fallbackCopy(text); }}
    var old = btn.textContent;
    btn.textContent = 'Copied ✓';
    setTimeout(function () {{ btn.textContent = old; }}, 1400);
  }});
}})();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    build()
