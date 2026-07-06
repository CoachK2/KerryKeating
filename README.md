# The Confident Coach — v3.0 build pipeline

Everything for the v3.0 release of *The Confident Coach* (35 AI prompts for basketball
coaches, sold as a $29 download on Payhip).

## What's here

| File | What it is |
|------|------------|
| `content.py` | The entire book as structured data. **Edit the book here.** |
| `build_pdf.py` | Builds the main PDF, the standalone quick-reference card, and the prompt pack |
| `build_html.py` | Builds the interactive single-file HTML edition |
| `V3_EDIT_NOTES.md` | The v2 → v3 edit memo: every fix, the format/protection reasoning, marketing notes |
| `dist/` | Ready-to-ship output (committed so you can grab it without rebuilding) |

## Ship to Payhip

Upload these from `dist/` as the product files:

1. `The_Confident_Coach_v3.pdf` — the book (82 pages)
2. `The_Confident_Coach_v3.html` — interactive edition (search, copy buttons, dark mode)
3. `The_Confident_Coach_Quick_Reference.pdf` — printable one-page lookup card
4. `prompt_pack/` — zip this folder first (`cd dist && zip -r Prompt_Pack.zip prompt_pack`)

**Turn on Payhip's PDF stamping** for the product. It writes each buyer's name/email onto the
PDF at delivery — the practical anti-sharing measure (see `V3_EDIT_NOTES.md` §4).

## Rebuilding after an edit

Requires Python 3 with `reportlab` (`pip install reportlab`).

```
python3 build_pdf.py     # dist/The_Confident_Coach_v3.pdf, quick-ref card, prompt_pack/
python3 build_html.py    # dist/The_Confident_Coach_v3.html
```

To hand-stamp a copy sold outside Payhip:

```
python3 build_pdf.py --stamp "Jane Doe (jane@email.com)"
```

## How the book is structured

- All copy lives in `content.py`: `META` (title, version, year, URLs), `FRONT` (front-matter
  sections), `PARTS` (13 parts × prompts), `QUICK_REF`, `CLOSING`.
- Prompt numbers are assigned automatically from order, so you can insert or reorder prompts
  without renumbering anything. Cross-references are written as `[[prompt-id]]` and resolve at
  build time.
- New-in-3.0 prompts carry `"new_in_v3": True`, which renders the red NEW badges. Remove those
  flags when v4 ships.
