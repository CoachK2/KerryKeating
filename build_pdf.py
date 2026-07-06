# -*- coding: utf-8 -*-
"""Build The Confident Coach v3.0 PDF, prompt pack, and quick reference card.

Usage:
    python3 build_pdf.py                     # build everything into dist/
    python3 build_pdf.py --stamp "Jane Doe (jane@email.com)"
                                             # optional: stamp a buyer name on
                                             # every page footer (Payhip's PDF
                                             # stamping does this automatically;
                                             # this flag is for manual sales)
"""
import argparse
import os
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate, Flowable, Frame, KeepTogether, NextPageTemplate,
    PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle,
)

import content

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")
PAGE_W, PAGE_H = letter
MARGIN = 0.9 * inch

NUMBERS = content.prompt_numbers()

INK = colors.HexColor("#1a1a1a")
ACCENT = colors.HexColor("#c8102e")      # deep basketball red
SLATE = colors.HexColor("#444444")
BOX_BG = colors.HexColor("#f4f4f4")
BOX_EDGE = colors.HexColor("#cccccc")
TIP_BG = colors.HexColor("#fdf3e0")
TIP_EDGE = colors.HexColor("#e0a422")
GOOD_BG = colors.HexColor("#eef4ee")
GOOD_EDGE = colors.HexColor("#88aa88")


def esc(text):
    """Escape XML, then restore the small allowed markup set (<b>, <br/>)."""
    text = content.resolve_refs(text, NUMBERS)
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    for tag in ("b", "i"):
        text = text.replace("&lt;%s&gt;" % tag, "<%s>" % tag)
        text = text.replace("&lt;/%s&gt;" % tag, "</%s>" % tag)
    text = text.replace("&lt;br/&gt;", "<br/>")
    return text


# ---------------------------------------------------------------------------
# Styles
# ---------------------------------------------------------------------------
S = {}
S["body"] = ParagraphStyle("body", fontName="Helvetica", fontSize=10.5,
                           leading=15, textColor=INK, spaceAfter=8)
S["kicker"] = ParagraphStyle("kicker", parent=S["body"], fontName="Helvetica-Bold",
                             fontSize=10, textColor=ACCENT, spaceAfter=2,
                             spaceBefore=0)
S["section-title"] = ParagraphStyle("section-title", parent=S["body"],
                                    fontName="Helvetica-Bold", fontSize=19,
                                    leading=23, spaceAfter=14)
S["h"] = ParagraphStyle("h", parent=S["body"], fontName="Helvetica-Bold",
                        fontSize=11.5, spaceBefore=12, spaceAfter=6,
                        textColor=INK)
S["prompt-title"] = ParagraphStyle("prompt-title", parent=S["body"],
                                   fontName="Helvetica-Bold", fontSize=15,
                                   leading=19, spaceBefore=0, spaceAfter=4)
S["use-case"] = ParagraphStyle("use-case", parent=S["body"], fontSize=10.5,
                               textColor=SLATE, spaceAfter=10)
S["bullet"] = ParagraphStyle("bullet", parent=S["body"], leftIndent=14,
                             bulletIndent=2, spaceAfter=5)
S["mono"] = ParagraphStyle("mono", fontName="Courier", fontSize=8.8,
                           leading=12, textColor=INK, spaceAfter=0)
S["tip"] = ParagraphStyle("tip", parent=S["body"], fontSize=10, leading=14,
                          spaceAfter=0)
S["qa-q"] = ParagraphStyle("qa-q", parent=S["body"], fontName="Helvetica-Bold",
                           spaceAfter=1)
S["qa-a"] = ParagraphStyle("qa-a", parent=S["body"], spaceAfter=8)
S["part-kicker"] = ParagraphStyle("part-kicker", parent=S["kicker"],
                                  fontSize=13, spaceAfter=6)
S["part-title"] = ParagraphStyle("part-title", parent=S["section-title"],
                                 fontSize=23, leading=27, spaceAfter=6)
S["part-tag"] = ParagraphStyle("part-tag", parent=S["body"], fontSize=12,
                               textColor=SLATE, spaceAfter=0)
S["toc-head"] = ParagraphStyle("toc-head", parent=S["body"],
                               fontName="Helvetica-Bold", fontSize=11,
                               spaceBefore=10, spaceAfter=4, textColor=ACCENT)
S["toc-item"] = ParagraphStyle("toc-item", parent=S["body"], fontSize=10.5,
                               leading=14.5, leftIndent=14, spaceAfter=0)
S["center"] = ParagraphStyle("center", parent=S["body"], alignment=TA_CENTER)


_SMALL_WORDS = {"a", "an", "and", "for", "in", "of", "on", "or", "the", "to", "up", "with"}


def titlecase(text):
    """Title-case an ALL CAPS heading without breaking AI, apostrophes, or 5."""
    words = []
    for i, w in enumerate(text.split()):
        lw = w.lower()
        if lw == "ai":
            words.append("AI")
        elif i > 0 and lw in _SMALL_WORDS:
            words.append(lw)
        else:
            words.append(lw[:1].upper() + lw[1:])
    return " ".join(words)


def _site_links():
    """Both program URLs as clickable links."""
    return ('<link href="https://%s" color="#c8102e">%s</link>'
            '&nbsp;&nbsp;·&nbsp;&nbsp;'
            '<link href="https://%s" color="#c8102e">%s</link>'
            % (content.META["site_url"].replace("www.", ""), content.META["site_url"],
               content.META["url"].replace("www.", ""), content.META["url"]))


class Bookmark(Flowable):
    """Invisible flowable: registers a PDF outline entry + link anchor."""
    _keys = set()

    def __init__(self, key, title, level=0):
        Flowable.__init__(self)
        self.key, self.title, self.level = key, title, level
        self.width = self.height = 0

    def draw(self):
        self.canv.bookmarkPage(self.key)
        if self.key not in Bookmark._keys:
            Bookmark._keys.add(self.key)
            self.canv.addOutlineEntry(self.title, self.key, self.level, closed=False)


def boxed(paras, bg, edge, pad=10):
    t = Table([[paras]], colWidths=[PAGE_W - 2 * MARGIN - 8])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.8, edge),
        ("LEFTPADDING", (0, 0), (-1, -1), pad),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad),
        ("TOPPADDING", (0, 0), (-1, -1), pad - 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), pad - 2),
    ]))
    return t


def prompt_box(text):
    """Monospace box; each logical line is its own Paragraph so long lines
    re-flow cleanly instead of breaking mid-phrase."""
    paras = []
    for line in content.resolve_refs(text, NUMBERS).split("\n"):
        if line.strip():
            safe = (line.replace("&", "&amp;").replace("<", "&lt;")
                        .replace(">", "&gt;"))
            paras.append(Paragraph(safe, S["mono"]))
        else:
            paras.append(Spacer(1, 6))
    return boxed(paras, BOX_BG, BOX_EDGE)


def tip_box(text):
    p = Paragraph("<b>COACH TIP:</b> " + esc(text), S["tip"])
    return boxed([p], TIP_BG, TIP_EDGE)


def good_box(text):
    return boxed([Paragraph(esc(text), S["tip"])], GOOD_BG, GOOD_EDGE)


def bullets(items):
    out = []
    for lead, rest in items:
        if lead:
            txt = "<b>%s</b> %s" % (esc(lead), esc(rest)) if rest else "<b>%s</b>" % esc(lead)
        else:
            txt = esc(rest)
        out.append(Paragraph(txt, S["bullet"], bulletText="■"))
    return out


def render_blocks(blocks):
    flow = []
    for kind, data in blocks:
        if kind == "p":
            flow.append(Paragraph(esc(data), S["body"]))
        elif kind == "h":
            flow.append(Paragraph(esc(data), S["h"]))
        elif kind == "b":
            flow.extend(bullets(data))
            flow.append(Spacer(1, 4))
        elif kind == "box":
            flow.append(prompt_box(data))
            flow.append(Spacer(1, 8))
        elif kind == "tip":
            flow.append(Spacer(1, 4))
            flow.append(tip_box(data))
            flow.append(Spacer(1, 8))
        elif kind == "qa":
            for q, a in data:
                flow.append(Paragraph(esc(q), S["qa-q"]))
                flow.append(Paragraph(esc(a), S["qa-a"]))
    return flow


# ---------------------------------------------------------------------------
# Page furniture
# ---------------------------------------------------------------------------
STAMP = [None]  # mutable slot for the optional buyer stamp


def draw_footer(canv, doc):
    canv.saveState()
    canv.setFont("Helvetica", 8)
    canv.setFillColor(SLATE)
    canv.drawString(MARGIN, 0.55 * inch, content.META["title"])
    canv.drawCentredString(PAGE_W / 2, 0.55 * inch, str(canv.getPageNumber()))
    canv.drawRightString(PAGE_W - MARGIN, 0.55 * inch,
                         "© %s %s" % (content.META["year"], content.META["company"]))
    if STAMP[0]:
        canv.setFont("Helvetica", 6.5)
        canv.setFillColor(colors.HexColor("#999999"))
        canv.drawCentredString(PAGE_W / 2, 0.38 * inch,
                               "Licensed to %s" % STAMP[0])
    canv.restoreState()


def draw_cover(canv, doc):
    canv.saveState()
    canv.setFillColor(colors.HexColor("#111111"))
    canv.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
    canv.setFillColor(ACCENT)
    canv.rect(0, PAGE_H - 0.35 * inch, PAGE_W, 0.35 * inch, stroke=0, fill=1)
    canv.rect(0, 0, PAGE_W, 0.35 * inch, stroke=0, fill=1)

    canv.setFillColor(colors.white)
    canv.setFont("Helvetica-Bold", 44)
    y = PAGE_H - 2.5 * inch
    for line in content.META["cover_title"]:
        canv.drawCentredString(PAGE_W / 2, y, line)
        y -= 0.75 * inch

    canv.setFont("Helvetica", 13.5)
    canv.setFillColor(colors.HexColor("#e8e8e8"))
    canv.drawCentredString(PAGE_W / 2, y - 0.1 * inch, content.META["subtitle"])

    # topic grid, 3 columns
    topics = content.META["cover_topics"]
    canv.setFont("Helvetica", 10.5)
    gy = y - 1.3 * inch
    col_x = [PAGE_W * 0.22, PAGE_W * 0.5, PAGE_W * 0.78]
    for i, topic in enumerate(topics):
        cx = col_x[i % 3]
        canv.setFillColor(ACCENT)
        canv.drawCentredString(cx - (canv.stringWidth(topic, "Helvetica", 10.5) / 2) - 10, gy, "■")
        canv.setFillColor(colors.HexColor("#e8e8e8"))
        canv.drawCentredString(cx + 4, gy, topic)
        if i % 3 == 2:
            gy -= 0.42 * inch

    canv.setFillColor(colors.white)
    canv.setFont("Helvetica-Bold", 15)
    canv.drawCentredString(PAGE_W / 2, 2.4 * inch, "VERSION %s" % content.META["version"])
    canv.setFont("Helvetica", 11)
    canv.setFillColor(colors.HexColor("#cccccc"))
    canv.drawCentredString(PAGE_W / 2, 1.65 * inch, content.META["brand_line1"])
    canv.drawCentredString(PAGE_W / 2, 1.45 * inch, content.META["brand_line2"])
    canv.restoreState()


# ---------------------------------------------------------------------------
# Document assembly
# ---------------------------------------------------------------------------
def build_book(path):
    doc = BaseDocTemplate(
        path, pagesize=letter,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=MARGIN, bottomMargin=MARGIN,
        title=content.META["pdf_title"], author=content.META["pdf_author"],
        subject=content.META["subtitle"],
        creator="The Confident Coach build pipeline",
    )
    frame = Frame(MARGIN, MARGIN, PAGE_W - 2 * MARGIN, PAGE_H - 2 * MARGIN, id="main")
    doc.addPageTemplates([
        PageTemplate(id="cover", frames=[frame], onPage=draw_cover),
        PageTemplate(id="page", frames=[frame], onPage=draw_footer),
    ])

    story = []

    # --- cover (drawn by onPage; the frame stays empty) ---
    story.append(NextPageTemplate("page"))
    story.append(Spacer(1, 1))
    story.append(PageBreak())

    # --- title page ---
    story.append(Spacer(1, 1.1 * inch))
    story.append(Paragraph("<i>%s</i>" % esc(content.META["epigraph"]), S["center"]))
    story.append(Spacer(1, 0.35 * inch))
    story.append(Paragraph("<i>%s</i>" % esc(content.META["epigraph2"]), S["center"]))
    story.append(Spacer(1, 0.9 * inch))
    story.append(Paragraph("<font size=26><b>%s</b></font>" % esc(content.META["title"]), S["center"]))
    story.append(Spacer(1, 14))
    story.append(Paragraph(esc(content.META["subtitle"]), S["center"]))
    story.append(Spacer(1, 0.6 * inch))
    story.append(Paragraph("Version %s (%s)" % (content.META["version"], content.META["edition"]), S["center"]))
    story.append(Paragraph("© %s %s. All rights reserved." % (content.META["year"], content.META["company"]), S["center"]))
    story.append(Spacer(1, 10))
    story.append(Paragraph("<font size=8.5 color='#666666'>%s</font>" % esc(content.META["rights"]), S["center"]))
    story.append(Spacer(1, 0.6 * inch))
    story.append(Paragraph("%s. %s." % (content.META["brand_line1"], content.META["brand_line2"]), S["center"]))
    story.append(Paragraph(_site_links(), S["center"]))
    story.append(PageBreak())

    # --- front matter sections before the TOC: why + what's new ---
    front_by_id = {sec["id"]: sec for sec in content.FRONT}
    pre_toc = ["why", "whats-new"]
    post_toc = [sec["id"] for sec in content.FRONT if sec["id"] not in pre_toc]

    def front_section(sec, kicker="FRONT MATTER"):
        key = "front-" + sec["id"]
        story.append(Bookmark(key, titlecase(sec["title"]), 0))
        if kicker:
            story.append(Paragraph(kicker, S["kicker"]))
        story.append(Paragraph('<a name="%s"/>%s' % (key, esc(sec["title"])), S["section-title"]))
        story.extend(render_blocks(sec["blocks"]))
        story.append(PageBreak())

    for sid in pre_toc:
        front_section(front_by_id[sid], kicker=None)

    # --- table of contents (clickable) ---
    story.append(Bookmark("toc", "Table of Contents", 0))
    story.append(Paragraph('<a name="toc"/>TABLE OF CONTENTS', S["section-title"]))
    story.append(Paragraph("FRONT MATTER", S["toc-head"]))
    for sec in content.FRONT:
        story.append(Paragraph('<link href="#front-%s">%s</link>'
                               % (sec["id"], esc(titlecase(sec["title"]))), S["toc-item"]))
    for part in content.PARTS:
        story.append(Paragraph("PART %s — %s" % (part["numeral"], esc(part["title"])), S["toc-head"]))
        for n, _part, prompt in content.numbered_prompts():
            if _part is part:
                new_flag = '  <font color="#c8102e" size="8"><b>NEW</b></font>' if prompt.get("new_in_v3") else ""
                story.append(Paragraph('<link href="#prompt-%s">%d. %s</link>%s'
                                       % (prompt["id"], n, esc(prompt["title"]), new_flag), S["toc-item"]))
    story.append(Paragraph("BACK MATTER", S["toc-head"]))
    story.append(Paragraph('<link href="#quick-ref">Quick Reference Card</link>', S["toc-item"]))
    story.append(Paragraph('<link href="#closing">Ready to Put This to Work</link>', S["toc-item"]))
    story.append(PageBreak())

    # --- remaining front matter ---
    for sid in post_toc:
        front_section(front_by_id[sid])

    # --- parts and prompts ---
    for part in content.PARTS:
        part_key = "part-%s" % part["numeral"]
        story.append(Bookmark(part_key, "Part %s: %s" % (part["numeral"], titlecase(part["title"])), 0))
        story.append(Spacer(1, 2.4 * inch))
        story.append(Paragraph("PART %s" % part["numeral"], S["part-kicker"]))
        story.append(Paragraph(esc(part["title"]), S["part-title"]))
        story.append(Paragraph(esc(part["tagline"]), S["part-tag"]))
        story.append(PageBreak())

        for n, _part, prompt in content.numbered_prompts():
            if _part is not part:
                continue
            key = "prompt-%s" % prompt["id"]
            new_flag = ' <font color="#c8102e" size="9"><b>NEW IN 3.0</b></font>' if prompt.get("new_in_v3") else ""
            head = [
                Bookmark(key, "%d. %s" % (n, prompt["title"]), 1),
                Paragraph('<a name="%s"/>%d. %s%s' % (key, n, esc(prompt["title"]), new_flag), S["prompt-title"]),
                Paragraph("<b>Use Case:</b> %s" % esc(prompt["use_case"]), S["use-case"]),
                Paragraph("WHY THIS MATTERS", S["h"]),
            ]
            head.extend(Paragraph(esc(p), S["body"]) for p in prompt["why"])
            story.append(KeepTogether(head))

            story.append(Paragraph("THE PROMPT", S["h"]))
            story.append(prompt_box(prompt["prompt"]))
            story.append(Spacer(1, 4))

            story.append(KeepTogether([
                Paragraph("WHAT GOOD OUTPUT LOOKS LIKE", S["h"]),
                good_box(prompt["good"]),
            ]))

            it_flow = [Paragraph("HOW TO ITERATE", S["h"])]
            for lead, line in prompt["iterate"]:
                it_flow.append(Paragraph('<b>%s:</b> "%s"' % (esc(lead), esc(line)), S["body"]))
            it_flow.append(Spacer(1, 6))
            it_flow.append(tip_box(prompt["tip"]))
            story.append(KeepTogether(it_flow))
            story.append(PageBreak())

    # --- quick reference card ---
    story.append(Bookmark("quick-ref", "Quick Reference Card", 0))
    story.append(Paragraph("BACK MATTER", S["kicker"]))
    story.append(Paragraph('<a name="quick-ref"/>QUICK REFERENCE CARD', S["section-title"]))
    story.append(Paragraph(esc(content.QUICK_REF_INTRO), S["body"]))
    story.append(Spacer(1, 6))
    for category, items in content.QUICK_REF:
        cat_flow = [Paragraph(esc(category), S["toc-head"])]
        for label, pid in items:
            cat_flow.append(Paragraph(
                '<link href="#prompt-%s">%s  →  Prompt %d</link>'
                % (pid, esc(label), NUMBERS[pid]), S["toc-item"]))
        story.append(KeepTogether(cat_flow))
    story.append(PageBreak())

    # --- closing page ---
    story.append(Bookmark("closing", "Ready to Put This to Work", 0))
    story.append(Paragraph('<a name="closing"/> ', S["body"]))
    story.append(Spacer(1, 1.6 * inch))
    story.append(Paragraph("<font size=20><b>%s</b></font>" % esc(content.CLOSING["title"]), S["center"]))
    story.append(Spacer(1, 24))
    for line in content.CLOSING["lines"]:
        if line:
            story.append(Paragraph(esc(line), S["center"]))
        else:
            story.append(Spacer(1, 14))
    story.append(Spacer(1, 0.8 * inch))
    story.append(Paragraph("<font size=17><b>%s</b></font>" % esc(content.CLOSING["big_line"]), S["center"]))
    story.append(Spacer(1, 0.8 * inch))
    story.append(Paragraph(_site_links(), S["center"]))
    story.append(Paragraph("© %s %s" % (content.META["year"], content.META["company"]), S["center"]))

    doc.build(story)


# ---------------------------------------------------------------------------
# Quick reference card (standalone one-pager)
# ---------------------------------------------------------------------------
def build_quick_ref(path):
    doc = BaseDocTemplate(
        path, pagesize=letter,
        leftMargin=0.6 * inch, rightMargin=0.6 * inch,
        topMargin=0.55 * inch, bottomMargin=0.5 * inch,
        title="The Confident Coach v%s — Quick Reference Card" % content.META["version"],
        author=content.META["pdf_author"],
    )
    col_gap = 0.35 * inch
    col_w = (PAGE_W - 1.2 * inch - col_gap) / 2
    col_h = PAGE_H - 1.05 * inch - 0.75 * inch
    frames = [
        Frame(0.6 * inch, 0.5 * inch, col_w, col_h, id="c1"),
        Frame(0.6 * inch + col_w + col_gap, 0.5 * inch, col_w, col_h, id="c2"),
    ]

    def header(canv, _doc):
        canv.saveState()
        canv.setFont("Helvetica-Bold", 15)
        canv.setFillColor(INK)
        canv.drawString(0.6 * inch, PAGE_H - 0.62 * inch,
                        "THE CONFIDENT COACH — QUICK REFERENCE CARD")
        canv.setFont("Helvetica", 8.5)
        canv.setFillColor(SLATE)
        canv.drawString(0.6 * inch, PAGE_H - 0.82 * inch,
                        "Find the situation. Use the prompt.  ·  v%s  ·  © %s %s  ·  %s"
                        % (content.META["version"], content.META["year"],
                           content.META["company"], content.META["site_url"]))
        canv.setStrokeColor(ACCENT)
        canv.setLineWidth(2)
        canv.line(0.6 * inch, PAGE_H - 0.92 * inch, PAGE_W - 0.6 * inch, PAGE_H - 0.92 * inch)
        canv.restoreState()

    doc.addPageTemplates([PageTemplate(id="card", frames=frames, onPage=header)])

    cat_style = ParagraphStyle("qr-cat", fontName="Helvetica-Bold", fontSize=9.5,
                               leading=12, textColor=ACCENT, spaceBefore=8, spaceAfter=3)
    item_style = ParagraphStyle("qr-item", fontName="Helvetica", fontSize=8.8,
                                leading=12.2, textColor=INK, spaceAfter=0)

    story = []
    for category, items in content.QUICK_REF:
        flow = [Paragraph(category, cat_style)]
        for label, pid in items:
            flow.append(Paragraph("%s  →  <b>%d</b>" % (esc(label), NUMBERS[pid]), item_style))
        story.append(KeepTogether(flow))
    doc.build(story)


# ---------------------------------------------------------------------------
# Prompt pack (.txt files)
# ---------------------------------------------------------------------------
def build_prompt_pack(pack_dir):
    os.makedirs(pack_dir, exist_ok=True)
    for old in os.listdir(pack_dir):
        if old.endswith(".txt"):
            os.remove(os.path.join(pack_dir, old))
    for n, part, prompt in content.numbered_prompts():
        slug = re.sub(r"[^a-z0-9]+", "_", prompt["title"].lower()).strip("_")
        fname = "%02d_%s.txt" % (n, slug)
        header = (
            "%s v%s | Prompt %d: %s\n"
            "Use case: %s\n"
            "Fill in every [bracket], then paste the whole thing into ChatGPT, Claude, or Gemini.\n"
            "%s\n\n" % (
                content.META["title"], content.META["version"], n, prompt["title"],
                prompt["use_case"], "-" * 72,
            )
        )
        with open(os.path.join(pack_dir, fname), "w") as f:
            f.write(header + content.resolve_refs(prompt["prompt"], NUMBERS) + "\n")
    with open(os.path.join(pack_dir, "00_README.txt"), "w") as f:
        f.write(
            "THE CONFIDENT COACH v%s - PROMPT PACK\n"
            "\n"
            "One file per prompt, numbered to match the book.\n"
            "Open the prompt you need, copy everything below the divider line,\n"
            "replace the [bracketed text] with your details, and paste it into\n"
            "ChatGPT, Claude, or Gemini.\n"
            "\n"
            "Start with 01 (Core Philosophy Builder). Save the output and paste\n"
            "it at the top of every other prompt.\n"
            "\n"
            "© %s %s. Licensed for personal use by the purchaser.\n"
            % (content.META["version"], content.META["year"], content.META["company"])
        )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stamp", default=None,
                    help="Optional buyer name/email stamped on every page footer")
    args = ap.parse_args()
    STAMP[0] = args.stamp

    os.makedirs(OUT_DIR, exist_ok=True)
    book_path = os.path.join(OUT_DIR, "The_Confident_Coach_v3.pdf")
    card_path = os.path.join(OUT_DIR, "The_Confident_Coach_Quick_Reference.pdf")
    pack_dir = os.path.join(OUT_DIR, "prompt_pack")

    build_book(book_path)
    Bookmark._keys.clear()
    build_quick_ref(card_path)
    build_prompt_pack(pack_dir)

    print("built:", book_path)
    print("built:", card_path)
    print("built:", pack_dir, "(%d files)" % len(os.listdir(pack_dir)))


if __name__ == "__main__":
    main()
