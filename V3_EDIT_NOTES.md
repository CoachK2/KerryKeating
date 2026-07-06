# The Confident Coach — v3.0 Edit Notes

Review of `The_Confident_Coach_v6.pdf` (labeled "Version 2.0", 61 pages) ahead of the v3.0 release.
Everything in this memo has been applied in `content.py` and is reflected in the generated
`dist/The_Confident_Coach_v3.pdf`. Page numbers reference the v2 PDF.

---

## 1. Bugs and mechanical fixes

| # | Page | Issue | Fix |
|---|------|-------|-----|
| 1 | p.26 (Prompt 8, How to Iterate) | `Q&A;` — a stray HTML-entity semicolon: "If you want Q&A; prep" | "If you want Q&A prep" |
| 2 | p.59 (Quick Reference Card) | "**Scout** your timeouts → Prompt 12" — Prompt 12 is about scripting timeouts, not scouting them | "**Script** your timeouts" |
| 3 | Cover, title page, PDF metadata | Version confusion: the file is named v6, the cover says "VERSION 2.0", metadata title is "The Confident Coach v2.0" | All version strings now read **Version 3.0 / Third Edition**; PDF metadata title is "The Confident Coach v3.0". Keep the sales filename in sync (`The_Confident_Coach_v3.pdf`) |
| 4 | Title page, back cover | "© 2025 Row9 LLC" but this release ships in 2026 | "© 2026 Row9 LLC" |
| 5 | p.5 (TOC) | TOC titles don't match body titles: TOC says "Season Philosophy Letter" (body: "Season Philosophy Letter to Team") and "Team Rules and Standards" (body: "Team Rules and Standards (Player-Driven)") | TOC is now generated from the same data as the body, so they can never drift |
| 6 | p.11, p.43, p.56 | Broken mid-phrase line wraps inside prompt boxes ("…team culture, and / off-season planning"; "even-keeled (find / triggers),"; "do not engage social / media,") | Prompt-box text is re-flowed by the layout engine instead of hard-wrapped, so lines break cleanly |
| 7 | Whole file | PDF has no bookmarks and the TOC isn't clickable; metadata is untagged | v3 build adds PDF bookmarks (sidebar navigation), a clickable TOC, and full metadata. For a paid PDF read on phones, in-document navigation matters |

## 2. Tightening and consistency

1. **Practice what the book preaches on em dashes.** The starter template and the voice guidance
   both tell the AI "Don't use em dashes," yet the book's own body copy uses them (e.g. p.15
   "Coachability — can you take feedback…"). v3 body copy now follows its own advice: periods
   and commas.
2. **Future-proof the setup chapter.** The ChatGPT/Claude/Gemini walkthroughs referenced exact
   button names and screen positions ("Click your name or initials in the bottom-left corner").
   These UIs change every few months and stale instructions read as an out-of-date product.
   v3 rewrites the steps around stable anchors ("open Settings and look for Personalization or
   Custom Instructions") plus what the screen should say when you're in the right place.
3. **Standardize the six-section prompt skeleton.** A few prompts drifted in the "How to Iterate"
   lead-ins and title casing between the TOC, part openers, and body. All 35 prompts now use the
   identical structure: Use Case, Why This Matters, The Prompt, What Good Output Looks Like,
   How to Iterate (three "If … :" lines), Coach Tip.
4. **Replace "What's New in Version 2.0"** with a "What's New in Version 3.0" section that sells
   the update (buyers who own v2 get it free, same as before — that goodwill line stays).
5. **Keep the strongest copy untouched.** The voice of the book is its best feature ("Coaching
   kids is the easy part. Coaching their parents is what makes you old."). Editing was limited
   to mechanics and consistency; no flattening of the voice.

## 3. What v3 adds (the reason to re-download)

At $29, a version bump should carry new value, not just fixes:

1. **Five new prompts** (30 → 35), filling the real gaps in the v2 lineup:
   - **Mid-Season Player Check-In** (Part II) — the 10-minute conversation that keeps bench players bought in.
   - **Tryouts, Cuts, and Roster Decisions** (Part III) — evaluation criteria plus the cut conversation, the hardest talk of the year.
   - **Communicating with Your AD and Administration** (Part IV) — the ally you need before you need them.
   - **Injury Response and Return-to-Play Communication** (Part XI) — coordinating player, parents, and trainer without practicing medicine.
   - **Fundraising and Booster Club Playbook** (Part XIII) — money and boosters, handled cleanly.
2. **Prompt Pack** — every prompt as a plain `.txt` file (`dist/prompt_pack/`). Coaches stop
   copy-pasting out of a PDF on their phone. Zip this folder and attach it to the Payhip product
   as a second file.
3. **Standalone Quick Reference Card** (`dist/The_Confident_Coach_Quick_Reference.pdf`) — the
   lookup table as its own printable one-pager.
4. **Clickable navigation** — TOC links and PDF bookmarks.

## 4. Format and protection (the "can HTML be locked?" question)

Short version: **no downloadable format is copy-proof, so the PDF stays the sold file and the
HTML edition is a bonus, not a replacement.**

- **PDF passwords and permission flags strip in seconds** with free tools. They only annoy
  paying customers.
- **HTML is even less protectable than PDF.** It's styled text; "disable right-click" and
  "no-copy" JavaScript are cosmetic and break normal use (and the copy button is the whole
  point of a prompt product).
- **The practical deterrent is buyer stamping.** Enable **Payhip's PDF stamping** on the
  listing: it writes the buyer's name/email onto the PDF pages at delivery, so any shared copy
  identifies who shared it. This is free, invisible to honest buyers, and only works on PDF —
  the main reason PDF remains the primary format. (`build_pdf.py --stamp "Name (email)"` does
  the same thing locally for manual sales.)
- **Truly locked content means never handing over a file**: a login-gated web version
  (Payhip also sells courses/memberships, or Podia/Teachable). That adds hosting, accounts,
  and support burden. For a $29 niche product the bigger business risk is obscurity, not
  piracy — revisit gating only if sharing demonstrably shows up in sales.
- **Where HTML earns its keep is product feel, not protection**: the bundled
  `The_Confident_Coach_v3.html` has one-tap copy on every prompt, live search, dark mode, and
  a sidebar TOC. It makes the $29 feel like more; it is exactly as copyable as any ebook.

## 5. Marketing copy implications

- Cover and subtitle change: "**35** AI Prompts to Save Time, Get Organized, and Coach With Confidence".
- Payhip listing: lead with the five new prompts and the Prompt Pack; mention free update for
  existing buyers (this drives reviews and repeat trust).
- Keep the price at $29 — the added prompt pack and card justify it without a raise.

## 6. Not changed (deliberately)

- The 13-part structure and prompt order. Cross-references in the front matter (Prompts 1, 3,
  5, 8, 10) survive because new prompts were slotted into parts and all numbering is computed
  at build time from a single content source.
- The ■ square bullets, Coach Tip boxes, and monospace prompt boxes — that visual identity is
  recognizable from v2 and reads well in grayscale print.
- The "Built by Layup / A Row9 LLC Company" branding and www.k2layup.com URLs. (v3 adds
  **www.kerrykeating.com** as a clickable link alongside it on the title page, closing page,
  quick-reference card, and HTML footer — swap the order or drop k2layup.com by editing
  `META` in `content.py`.)
