# Thin-page enrichment runbook (honglifecalc.com)

Goal: make thin country calculator pages genuinely useful so Google indexes and ranks them.
Accuracy beats volume: never guess a figure. Every number is either computed by the page's own
calculator or checked today against an official / primary source that you cite on the page.

## Setup
1. Clone this repo (85hongdongwoo-sys/honglifecalc). Work in it.
2. `mkdir -p /tmp/hl_orig && cat pkg/site.tar.gz.part* | tar -xzf - -C /tmp/hl_orig` then `export HL_ORIG=/tmp/hl_orig`.
   (Assets for previews are in the same folder.)
3. Read `build/enrich_lib.py` (build(), table(), faq_html()) and 2–3 finished examples in `build/pages/`
   (e.g. `uk_pension.py`, `us_pmi.py`, `ca_cg.py`) — copy their structure and depth.

## For each page (take the first N from `build/enrich_queue.json` → "queue")
0. If `build/drafts/` has a script for the page, start from it: it is a finished draft whose official figures still need
   verifying (see `build/drafts/README.md` and the claims_*.json files there). Move it back to `build/pages/` when done.
1. Read the original page (`$HL_ORIG/<path>`): title, description, form inputs, help article, and the calc
   function (it may live in a shared JS file such as `/us/us.js`, `/ca/ca.js`, `/<cc>/salary/calc.js`).
   If the page already has a substantial article (several sections, tables, worked examples, sources),
   move it to "done" with note "already rich" and skip.
2. Find what people search: Search Console data is optional; otherwise use the obvious intents
   (how much / how long / when / rates for this year / examples at common amounts).
3. Verify every rule and rate that applies in the page's country for the current year with WebSearch +
   WebFetch on official sources (tax authority, statistics office, central bank, legislation, regulator).
   Note the date checked. If you cannot verify a figure, leave it out.
4. Compute worked examples with the page's own formula (re-implement it in Python, or run the page in
   Playwright and read `#out`). Cross-check one example against the live calculator output.
5. Write `build/pages/<cc>_<slug>.py` that calls `build(path, title, description, article, faq, form=?, calc=?)`:
   - Article in the page's own language (local language for country pages).
   - Sections: how it works + formula; current official figures table; 3–6 worked examples table;
     practical tips / common mistakes; FAQ (4–6 Q&A that answer real search questions with numbers);
     Sources line with links (rel="nofollow") and "checked <date>".
   - Title ≤ ~70 chars, description ≤ ~160 chars, both naming the year where relevant.
   - Fix calculator bugs or outdated defaults you find (e.g. old prices/rates) — keep input ids.
6. Run it → writes `overlay/<path>`.
7. Check rendering (desktop 1280 and mobile 390): no JS errors, `document.documentElement.scrollWidth`
   equals the viewport, no element in `main` extends past the right edge, `#out` shows sensible numbers
   that match your examples. Mobile tables already stack via enrich_lib CSS. Fix anything clipped.
8. Re-read the page text once for wrong numbers, wrong year, wrong currency, and language mistakes.

## Finish
- Move finished paths from "queue" to "done" in `build/enrich_queue.json`, and set each finished path to today's date (YYYY-MM-DD) in `build/lastmod.json` (sitemap lastmod + schema dateModified).
- Put a 2–3 sentence answer-first summary at the very top of the article (the key number or rule people search for, with the year), before the explanation.
- Commit `overlay/`, `build/pages/`, `build/enrich_queue.json` and push to main (message ends with the
  Co-Authored-By line). Wait for the "Deploy site" workflow to succeed and spot-check one live page.
- Add the finished URLs to the front of `com.queue` in `gsc_queue.json` of repo
  85hongdongwoo-sys/honglife-src-backup (the daily Search Console task requests indexing from it); push.
- Report in Korean (해요체), organised: pages done (with the key official figures used), bugs fixed,
  figures left out because they could not be verified, pages remaining.

Never: invent numbers, copy text from other sites, add third-party logos, touch `pkg/` or `tpkg/`.

## Thin pages added 2026-12-02 (queue items with "reason": "thin<250")
- Source: `build/thin_pages.json` — indexable pages (sim.json keep list) with fewer than 250 words of their own text.
- Pages with no Search Console impressions in 90 days may be held out of search (listed in `build/noindex_list.txt`
  under the "# 5. 얇은 페이지" block) until enriched. When you finish enriching such a page, delete its line from
  `build/noindex_list.txt` in the same commit so it returns to search.
- Japanese/Chinese pages can show a low word count only because they have no spaces; if the page already has a real
  article (several sections, examples, FAQ, sources), mark it done with note "already rich".

## Length and voice (user instruction, 2026-12-07) — applies to every page from now on
- **At least 6,000 characters** of article text per page (visible text inside `<article class="card help">`, counting
  spaces, not counting the calculator, byline/TOC or `<style>`). Measure it before committing and list the count per page in
  the report. Reach the length with real substance — more worked examples at common amounts, local rules explained,
  edge cases, "what changes if…" comparisons, a longer FAQ (8+ questions) — never with padding or repeating the same point.
  Every added number still follows the rules above (official source checked today, or the page's own formula).
- **Write so it doesn't read like AI.**
  - No stock openers or closers ("In this article…", "In conclusion", "Let's dive in", "It's important to note", "Whether you're…").
  - Don't repeat one template: vary section order and headings by topic, don't start every section with "Example first:",
    don't make every section a bullet list — use short paragraphs where a person would just talk.
  - Mix sentence lengths (still easy, short words), use concrete local detail (real local terms, how people actually
    say it in that country, the forms/offices they deal with), and give a plain opinion where one is useful ("pick the shorter term if you can afford it").
  - Few bold words (only the key number in a paragraph), no emoji, no hype words ("ultimate", "comprehensive", "seamless", "crucial", "delve").
  - Pages in different languages must not be word-for-word translations of each other; write each for its country.
  - Read the finished text once aloud in your head: if a sentence sounds like a brochure or a chatbot, rewrite it.

## Search words and review (user instruction, 2026-12-18) — applies to every enriched or new page
- **Use the words people in that country actually search.** Before writing, collect the page's real related searches and
  questions: run the "사람들이 묻는 질문 모으기" workflow (`.github/workflows/questions.yml`, inputs `seeds` = a file of
  `path|topic` lines, `branch` = result branch) — it returns Google autocomplete (related searches + question forms) for that
  country and language in `q.json` on the result branch. Also use Search Console queries for the page when available.
  Title leads with the main local query; headings, table rows and FAQ mirror the common query clusters (state/city variants,
  year variants, "how many X in 1 Y", "today", local spellings and synonyms) and answer each with a number. Use each phrase
  naturally, mostly once — no stuffing. List the clusters covered in the report.
- **New pages**: at least 3,000 characters of article text for CJK/Arabic-script pages and 6,000 for Latin-script pages,
  detailed and specific.
- **Independent review is mandatory.** After the pages are built, run a separate review agent that did not write them:
  it re-checks key facts on official sources, tests each calculator with its own independent calculation and edge cases,
  checks rendering at 1280/390, reads the text as a native editor, and checks title/description/JSON-LD. Fix every
  "must fix" item before committing, and mention the review result in the report.
