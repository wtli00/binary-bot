---
name: llm-wiki
description: "Karpathy's LLM Wiki: build/query interlinked markdown KB."
version: 2.7.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [wiki, knowledge-base, research, notes, markdown, rag-alternative]
    category: research
    related_skills: [obsidian, arxiv]
---

# Karpathy's LLM Wiki

Build and maintain a persistent, compounding knowledge base as interlinked markdown files.
Based on [Andrej Karpathy's LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).

Unlike traditional RAG (which rediscovers knowledge from scratch per query), the wiki
compiles knowledge once and keeps it current. Cross-references are already there.
Contradictions have already been flagged. Synthesis reflects everything ingested.

**Division of labor:** The human curates sources and directs analysis. The agent
summarizes, cross-references, files, and maintains consistency.

## When This Skill Activates

Use this skill when the user:
- Asks to create, build, or start a wiki or knowledge base
- Asks to ingest, add, or process a source into their wiki
- Asks a question and an existing wiki is present at the configured path
- Asks to lint, audit, or health-check their wiki
- References their wiki, knowledge base, or "notes" in a research context

## Wiki Location

**Location:** Set via `WIKI_PATH` environment variable (e.g. in `~/.hermes/.env`).

If unset, defaults to `~/wiki`.

```bash
WIKI="${WIKI_PATH:-$HOME/wiki}"
```

The wiki is just a directory of markdown files — open it in Obsidian, VS Code, or
any editor. No database, no special tooling required.

## Architecture: Three Layers

```
wiki/
├── SCHEMA.md           # Conventions, structure rules, domain config
├── index.md            # Sectioned content catalog with one-line summaries
├── log.md              # Chronological action log (append-only, rotated yearly)
├── raw/                # Layer 1: Immutable source material
│   ├── articles/       # Web articles, clippings
│   ├── papers/         # PDFs, arxiv papers
│   ├── transcripts/    # Meeting notes, interviews
│   └── assets/         # Images, diagrams referenced by sources
├── entities/           # Layer 2: Entity pages (people, orgs, products, models)
├── concepts/           # Layer 2: Concept/topic pages
├── comparisons/        # Layer 2: Side-by-side analyses
└── queries/            # Layer 2: Filed query results worth keeping
```

**Layer 1 — Raw Sources:** Immutable. The agent reads but never modifies these.
**Layer 2 — The Wiki:** Agent-owned markdown files. Created, updated, and
cross-referenced by the agent.
**Layer 3 — The Schema:** `SCHEMA.md` defines structure, conventions, and tag taxonomy.

## Resuming an Existing Wiki (CRITICAL — do this every session)

When the user has an existing wiki, **always orient yourself before doing anything**:

① **Read `SCHEMA.md`** — understand the domain, conventions, and tag taxonomy.
② **Read `index.md`** — learn what pages exist and their summaries.
③ **Scan recent `log.md`** — read the last 20-30 entries to understand recent activity.

```bash
WIKI="${WIKI_PATH:-$HOME/wiki}"
# Orientation reads at session start
read_file "$WIKI/SCHEMA.md"
read_file "$WIKI/index.md"
read_file "$WIKI/log.md" offset=<last 30 lines>
```

Only after orientation should you ingest, query, or lint. This prevents:
- Creating duplicate pages for entities that already exist
- Missing cross-references to existing content
- Contradicting the schema's conventions
- Repeating work already logged

For large wikis (100+ pages), also run a quick `search_files` for the topic
at hand before creating anything new.

## Initializing a New Wiki

When the user asks to create or start a wiki:

1. Determine the wiki path (from `$WIKI_PATH` env var, or ask the user; default `~/wiki`)
2. Create the directory structure above
3. Ask the user what domain the wiki covers — be specific
4. Write `SCHEMA.md` customized to the domain (see template below)
5. Write initial `index.md` with sectioned header
6. Write initial `log.md` with creation entry
7. Confirm the wiki is ready and suggest first sources to ingest

### SCHEMA.md Template

Adapt to the user's domain. The schema constrains agent behavior and ensures consistency:

```markdown
# Wiki Schema

## Domain
[What this wiki covers — e.g., "AI/ML research", "personal health", "startup intelligence"]

## Conventions
- File names: lowercase, hyphens, no spaces (e.g., `transformer-architecture.md`)
- Every wiki page starts with YAML frontmatter (see below)
- Use `[[wikilinks]]` to link between pages (minimum 2 outbound links per page)
- When updating a page, always bump the `updated` date
- Every new page must be added to `index.md` under the correct section
- Every action must be appended to `log.md`
- **Provenance markers:** On pages that synthesize 3+ sources, append `^[raw/articles/source-file.md]`
  at the end of paragraphs whose claims come from a specific source. This lets a reader trace each
  claim back without re-reading the whole raw file. Optional on single-source pages where the
  `sources:` frontmatter is enough.

## Frontmatter
  ```yaml
  ---
  title: Page Title
  created: YYYY-MM-DD
  updated: YYYY-MM-DD
  type: entity | concept | comparison | query | summary
  tags: [from taxonomy below]
  sources: [raw/articles/source-name.md]
  # Optional quality signals:
  confidence: high | medium | low        # how well-supported the claims are
  contested: true                        # set when the page has unresolved contradictions
  contradictions: [other-page-slug]      # pages this one conflicts with
  ---
  ```

`confidence` and `contested` are optional but recommended for opinion-heavy or fast-moving
topics. Lint surfaces `contested: true` and `confidence: low` pages for review so weak claims
don't silently harden into accepted wiki fact.

### raw/ Frontmatter

Raw sources ALSO get a small frontmatter block so re-ingests can detect drift:

```yaml
---
source_url: https://example.com/article   # original URL, if applicable
ingested: YYYY-MM-DD
sha256: <hex digest of the raw content below the frontmatter>
---
```

The `sha256:` lets a future re-ingest of the same URL skip processing when content is unchanged,
and flag drift when it has changed. Compute over the body only (everything after the closing
`---`), not the frontmatter itself.

## Tag Taxonomy
[Define 10-20 top-level tags for the domain. Add new tags here BEFORE using them.]

Example for AI/ML:
- Models: model, architecture, benchmark, training
- People/Orgs: person, company, lab, open-source
- Techniques: optimization, fine-tuning, inference, alignment, data
- Meta: comparison, timeline, controversy, prediction

Rule: every tag on a page must appear in this taxonomy. If a new tag is needed,
add it here first, then use it. This prevents tag sprawl.

## Page Thresholds
- **Create a page** when an entity/concept appears in 2+ sources OR is central to one source
- **Add to existing page** when a source mentions something already covered
- **DON'T create a page** for passing mentions, minor details, or things outside the domain
- **Split a page** when it exceeds ~200 lines — break into sub-topics with cross-links
- **Archive a page** when its content is fully superseded — move to `_archive/`, remove from index

## Entity Pages
One page per notable entity. Include:
- Overview / what it is
- Key facts and dates
- Relationships to other entities ([[wikilinks]])
- Source references

## Concept Pages
One page per concept or topic. Include:
- Definition / explanation
- Current state of knowledge
- Open questions or debates
- Related concepts ([[wikilinks]])

## Comparison Pages
Side-by-side analyses. Include:
- What is being compared and why
- Dimensions of comparison (table format preferred)
- Verdict or synthesis
- Sources

## Update Policy
When new information conflicts with existing content:
1. Check the dates — newer sources generally supersede older ones
2. If genuinely contradictory, note both positions with dates and sources
3. Mark the contradiction in frontmatter: `contradictions: [page-name]`
4. Flag for user review in the lint report
```

### index.md Template

The index is sectioned by type. Each entry is one line: wikilink + summary.

```markdown
# Wiki Index

> Content catalog. Every wiki page listed under its type with a one-line summary.
> Read this first to find relevant pages for any query.
> Last updated: YYYY-MM-DD | Total pages: N

## Entities
<!-- Alphabetical within section -->

## Concepts

## Comparisons

## Queries
```

**Scaling rule:** When any section exceeds 50 entries, split it into sub-sections
by first letter or sub-domain. When the index exceeds 200 entries total, create
a `_meta/topic-map.md` that groups pages by theme for faster navigation.

### log.md Template

```markdown
# Wiki Log

> Chronological record of all wiki actions. Append-only.
> Format: `## [YYYY-MM-DD] action | subject`
> Actions: ingest, update, query, lint, create, archive, delete
> When this file exceeds 500 entries, rotate: rename to log-YYYY.md, start fresh.

## [YYYY-MM-DD] create | Wiki initialized
- Domain: [domain]
- Structure created with SCHEMA.md, index.md, log.md
```

## Core Operations

### 1. Ingest

When the user provides a source (URL, file, paste), integrate it into the wiki:

① **Capture the raw source:**
   - URL → use `web_extract` to get markdown, save to `raw/articles/`
   - PDF → use `web_extract` (handles PDFs), save to `raw/papers/`
   - Pasted text → save to appropriate `raw/` subdirectory
   - Name the file descriptively: `raw/articles/karpathy-llm-wiki-2026.md`
   - **Add raw frontmatter** (`source_url`, `ingested`, `sha256` of the body).
     On re-ingest of the same URL: recompute the sha256, compare to the stored value —
     skip if identical, flag drift and update if different. This is cheap enough to
     do on every re-ingest and catches silent source changes.

② **Discuss takeaways** with the user — what's interesting, what matters for
   the domain. (Skip this in automated/cron contexts — proceed directly.)

③ **Check what already exists** — search index.md and use `search_files` to find
   existing pages for mentioned entities/concepts. This is the difference between
   a growing wiki and a pile of duplicates.

④ **Write or update wiki pages:**
   - **New entities/concepts:** Create pages only if they meet the Page Thresholds
     in SCHEMA.md (2+ source mentions, or central to one source)
   - **Existing pages:** Add new information, update facts, bump `updated` date.
     When new info contradicts existing content, follow the Update Policy.
   - **Cross-reference:** Every new or updated page must link to at least 2 other
     pages via `[[wikilinks]]`. Check that existing pages link back.
   - **Tags:** Only use tags from the taxonomy in SCHEMA.md
   - **Provenance:** On pages synthesizing 3+ sources, append `^[raw/articles/source.md]`
     markers to paragraphs whose claims trace to a specific source.
   - **Confidence:** For opinion-heavy, fast-moving, or single-source claims, set
     `confidence: medium` or `low` in frontmatter. Don't mark `high` unless the
     claim is well-supported across multiple sources.

⑤ **Update navigation:**
   - Add new pages to `index.md` under the correct section, alphabetically
   - Update the "Total pages" count and "Last updated" date in index header
   - Append to `log.md`: `## [YYYY-MM-DD] ingest | Source Title`
   - List every file created or updated in the log entry

⑥ **Report what changed** — list every file created or updated to the user.

A single source can trigger updates across 5-15 wiki pages. This is normal
and desired — it's the compounding effect.

### 2. Query

When the user asks a question about the wiki's domain:

① **Search the wiki FIRST — NON-NEGOTIABLE.** Before going to ADS, arXiv, web search, or ANY external source, ALWAYS search the wiki. Use `search_files` for the paper name, author names, and key terms across ALL wiki directories (`raw/papers/`, `concepts/`, `queries/`). Check multiple patterns: try both `Author+Year+Topic` and `vy-Author+Year+Topic` for prefixed files; try both content search (for wikilinks and references) and filename search (case-insensitive if needed). The user expects wiki-knowledge-first answers; jumping to external searches when the wiki already has the information wastes time, ignores compiled knowledge, and will be called out.
② **Read `index.md`** to identify relevant pages.
③ **For wikis with 100+ pages**, also `search_files` across all `.md` files
   for key terms — the index alone may miss relevant content.
④ **Read the relevant pages** using `read_file`.
⑤ **Synthesize an answer** from the compiled knowledge. Cite the wiki pages
   you drew from: "Based on [[page-a]] and [[page-b]]..."
⑥ **File valuable answers back** — if the answer is a substantial comparison,
   deep dive, or novel synthesis, create a page in `queries/` or `comparisons/`.
   Don't file trivial lookups — only answers that would be painful to re-derive.
⑦ **Update log.md** with the query and whether it was filed.

#### Evidence Audit (证据审计)

When the user questions a wiki claim's evidence basis (e.g., "how was this derived?", "is there evidence for this?", "are you making this up?"):

① **Trace the claim chain.** Read the wiki page → identify which cross-references and `^[raw/papers/...]` markers support the claim → read those raw papers to verify the actual evidence.
② **Classify the evidence.** Apply the checklist in `references/evidence-quality-checklist.md`: is it [OBS], [SIM], [THEORY], [INFER], or [SPEC]?
③ **Check for overclaiming.** Look for red-flag words: "often", "common", "many", "typically". Count how many distinct systems/objects actually support the claim.
④ **Check for misclassification.** Verify that cited examples actually belong to the claimed class (e.g., V603 Aql is a nova, not a VY Scl star).
⑤ **Correct the wiki.** Rewrite the claim with proper hedging, name specific systems, add `confidence:` and `contested:` frontmatter if needed.
⑥ **Log the correction.** Append to `log.md` with root cause analysis.

**This is the highest-value quality control action in the wiki.** Unchallenged overclaims silently harden into accepted fact. See `references/cv-accretion-disk-dynamics.md` for a case study (NSH evidence audit in VY Scl stars).

**Pitfall — pymupdf in execute_code vs terminal:** The `execute_code` tool runs in a sandboxed Python environment that may lack pymupdf. The `terminal` tool uses the system Python where pymupdf is installed. Always run PDF extraction scripts via `terminal`, not `execute_code`.

#### Paper Reading Guide (论文导读)

When the user asks for a **reading guide / 导读** of a paper already in `raw/`:

1. **Read the full raw file** (use `read_file` with offset/limit for long papers — read in chunks)
2. **Read related concept pages** that cite this paper (use `search_files` for the filename)
3. **Produce a structured Chinese guide** with these sections:
   - **论文元数据**: title, authors, journal, DOI
   - **核心问题**: what question does the paper answer?
   - **已有机制综述**: prior work reviewed in the paper (as a table if applicable)
   - **核心创新**: the novel contribution, explained with key equations
   - **关键结果与预测**: main results and predictions
   - **局限性与开放问题**: caveats and weaknesses
   - **wiki 知识网络中的位置**: how this paper connects to existing wiki concept pages (use `[[wikilinks]]`)
   - **建议阅读顺序**: which sections to read first
   - **一句话总结**: one-sentence distillation

4. **Offer to file it** in `queries/` if it's a substantial guide (>5 sections with cross-references)

**Pitfalls for reading guides:**
- Read the paper in FULL before writing the guide — don't rely on abstract alone
- Always cross-reference with concept pages already in the wiki — the user expects the guide to show how this paper fits into their existing knowledge network
- Include the **specific equations** that define the novel contribution (e.g., lift force formula)
- Mention the paper's **key figures** and what they show — these are visual anchors for the reader
- Use tables for comparisons (prior mechanisms vs. new mechanism)
- **Distinguish assumptions from proven claims** — if the paper assumes a premise without proving it (e.g., "gas stream flows asymmetrically" without derivation), say so explicitly in the guide. Don't present assumptions as established facts. Users will challenge you on this.

#### Finding Citable References for Paper Claims (找可引用文献)

When the user asks for citable references to support a specific claim they want to write in their paper (e.g., "帮我找一下可引用的文章"):

1. **Search the wiki FIRST** — use `search_files` for the claim's key terms across `raw/papers/`, `concepts/`, and `queries/`. Existing query pages often already contain the exact quotes needed.
2. **Read existing queries/comparisons** — check `queries/` pages that cover the topic. They often have direct quotes organized by paper.
3. **Read the raw papers** for the specific sections that support the claim. Use `search_files` on the raw paper to find relevant paragraphs.
4. **Present results organized by argument logic**, not by paper:
   - Lead with the foundational theory (analytical work)
   - Then numerical evidence (SPH/grid simulations)
   - Then observational confirmation
   - Each entry: paper citation + direct English quote + brief Chinese commentary
5. **Flag caveats**: distinguish theory from observation, note if the claim rests on unproven premises.
6. **Suggest paper-writing structure**: how to organize the citations in the manuscript (e.g., "先引用解析理论，再引用数值模拟，最后引用观测").

**Pitfall**: The user wants **original English quotes** (原文), not paraphrases. Always provide the exact passage from the paper, in a blockquote.

#### Finding Citable References with Original Quotes (文献引用检索)

When the user asks for citable references for a specific physical claim (e.g., "帮我找可引用的文章" / "附带原文"):

1. **Search the wiki FIRST** — use `search_files` for key terms across `raw/papers/`, `concepts/`, and `queries/`. Existing queries may already contain the quotes needed.
2. **Read existing query pages** that touch the topic — avoid duplicating quote extraction work.
3. **Read the raw papers** for the specific passages — don't rely on abstracts alone; the key quotes are often in §3–§5 of the body.
4. **Organize by paper**, each with: full citation (Author+Year, Journal, Volume, Page), the relevant English original quote in blockquote, and section reference.
5. **Add caveats** where the cited work is theoretical (simulation/model) vs observational — never present a simulation prediction as observed fact.
6. **Include writing guidance** — suggest citation order and framing for the user's paper.
7. **Save as a query page** (or add as a new Q section to an existing related query) with full `^[raw/papers/...]` provenance markers.

**Pitfall — don't create a separate page when the topic is already covered.** If the user's question is a natural extension of an existing query page (e.g., "find references for claim X" after discussing mechanism X), add a new Q section to the existing page rather than creating a duplicate. Check `queries/` for overlap before creating.

#### Adding Q&A to Existing Query Pages (迭代追加问答)

When the user asks to save a Q&A that is closely related to an existing query page:
- **Add a new Q section** (e.g., Q7, Q8) to the existing page rather than creating a separate page
- **Update the YAML frontmatter** `updated:` date and add any new `sources:` entries
- **Preserve the existing structure** — append after the last Q section, before the comparison table / See Also
- **Update provenance markers** if the new section draws from papers not yet in `sources:`

This avoids fragmentation: a single page with 7 related Q&As is more useful than 7 separate pages.

#### Cross-paper Comparison (跨论文比较)

When the user asks about the same topic across multiple papers (e.g., "does paper X discuss tilt origin?", "what does the review say about mechanism Y?"):

1. **Search the wiki** for all papers mentioning the topic (`search_files` on raw/ and concepts/)
2. **Read the relevant sections** of each paper (not just abstracts — search for the specific topic terms)
3. **Compare** what each paper says:
   - Do they agree on the mechanism/fact?
   - Does one paper's argument rest on assumptions another paper questions?
   - Is a mechanism proposed in one paper cited/approved/rejected/ignored by others?
   - If a major review omits a mechanism entirely, that silence is informative
4. **Present a comparison table** with columns: Paper | Position | Evidence Strength | Cited/Reused By Others?
5. **Note gaps** — absence of citation from a comprehensive review is a signal about community acceptance
6. **Be explicit about what's proven vs. assumed vs. speculated** — this is where users will push back hardest

### 3. Cross-Link Concepts ↔ Raw Papers

When the user asks to link concepts to their raw source papers (e.g., "link concepts and raw papers together", "don't let concepts and articles exist in isolation"):

This is a systematic operation to convert all informal paper references within concept pages
into formal `[[raw/papers/...]]` wikilinks and `^[raw/papers/...]` provenance markers.

**① Diagnostic scan.** Run a Python scan across all concept pages to find:
- **Backtick refs**: `` `filename.md` `` in body text that match raw files
- **Author+Year mentions**: patterns like `Author+Year` that match raw filenames
- **Broken raw wikilinks**: `[[raw/papers/xxx.md]]` pointing to non-existent files
- **Missing sources**: frontmatter `sources:` entries pointing to non-existent files

```python
import os, re
WIKI = os.environ.get("WIKI_PATH", os.path.expanduser("~/wiki"))
raw_dir = os.path.join(WIKI, "raw", "papers")
all_raw = set(f[:-3] for f in os.listdir(raw_dir) if f.endswith(".md"))

for slug in sorted_concept_slugs:
    fpath = f"{WIKI}/concepts/{slug}.md"
    with open(fpath) as f:
        content = f.read()
    body = content.split("---", 2)[2] if content.startswith("---") else content
    
    # Backtick refs matching raw files
    backticks = re.findall(r'`([\w\-.+%() ]+\.md)`', body)
    for bt in backticks:
        if bt.replace(".md", "") in all_raw:
            print(f"  BACKTICK: `{bt}` → should be wikilink")
    
    # Broken wikilinks to raw files — use [^\]]+ to capture &, ', and other filename chars
    for wl in re.findall(r'\[\[raw/papers/([^\]]+\.md)', body):
        if wl not in all_raw:
            print(f"  BROKEN: [[raw/papers/{wl}]]")
```

**CRITICAL — use `[^\]]+` for wikilink regex, not a restricted character class.** Filenames commonly contain `&`, `,`, `!`, `–`, `'`, `#`, and Unicode characters that `[\w\-.+%() ]` will miss. The pattern `[^\]]+` (one or more of anything except `]`) is always correct for wikilink targets. The same pattern applies to provenance markers: `r'\^\[raw/papers/([^\]]+\.md)'`.

A reusable comprehensive lint script is at `scripts/lint.py` (run with `python3 scripts/lint.py`).

**② Convert informal refs to wikilinks.** For each backtick reference:
```
OLD: `vy-Larwood+1996+tidally_induced_tilt.md`
NEW: [[raw/papers/vy-Larwood+1996+tidally_induced_tilt.md|Larwood+1996]]
```
Use `|Display Text` for readability (Author+Year is the standard display).

For Author+Year mentions in prose (e.g., "Hameury & Lasota 2005 showed..."), convert to:
```
[[raw/papers/vy-Hameury+2005+VY_disk_disappear.md|Hameury & Lasota 2005]]
```

**③ Add provenance markers.** On paragraphs that synthesize claims from specific sources, append `^[raw/papers/file.md]` at the paragraph end. This lets readers trace each claim back to its source without reading the entire raw file.

**④ Update frontmatter `sources:`.** Every raw file cited via wikilink or provenance marker in the body MUST appear in the frontmatter `sources:` list. Add missing entries. Remove any entries pointing to non-existent files.

**⑤ Bump `updated` date.** Every modified concept page must have its `updated:` date refreshed.

**⑥ Fix broken references.** If a backtick ref doesn't match any raw file:
- Check for typos (e.g., `swiching` → `switching`)
- Check if the file exists under a different prefix
- If the file truly doesn't exist, remove the reference or flag it

⑦ **Verify.** After all edits, re-run the diagnostic scan. All three issue types (backtick refs, broken wikilinks, missing source files) should be zero. Then run `scripts/verify-wikilinks.py` to confirm no broken concept/query links, and the full lint to confirm completeness.

See `references/cv-accretion-disk-dynamics.md` for domain-specific analytical patterns in CV accretion disk physics (superhump types, tidal instability, angular momentum, VY Scl state transitions).

See `references/mass-cross-linking.md` for the batch-assignment-by-source-directory technique used when 100+ orphan papers need linking — the approach that took this wiki from 40/200 to 192/200 linked in one session.

See `references/cv-accretion-disk-dynamics.md` for domain-specific analytical patterns in CV accretion disk physics (superhump types, tidal instability, angular momentum, VY Scl state transitions, evidence audit).

See `references/3to1-resonance-mode-coupling.md` for the detailed physics of how the 3:1 eccentric inner Lindblad resonance excites disk eccentricity via mode coupling (Lubow 1991). Use when writing about the circular→eccentric disk transition or explaining superhump excitation mechanism.

See `references/cv-angular-momentum-eccentricity.md` for how disk angular momentum changes during the circular-to-eccentric transition (Smith+2007, Murray+1998, Osaki+2013 TTI model).

See `references/arxiv-html-extraction.md` for the workflow of extracting specific information from arxiv HTML pages using browser_console JavaScript queries.

See `references/wiki-maintenance.md` for recurring maintenance patterns: deduplication, source_url management, cross-reference repair, PDF link format.

See `references/wiki-maintenance.md` for deduplication workflows, link audit checklists, and source_url handling rules.

See `references/arxiv-pdf-extraction.md` for arxiv PDF download patterns (urllib with User-Agent when curl/wget timeout), PyMuPDF text extraction, and wiki entry creation from downloaded papers.

**Pitfalls for cross-linking:**
- When matching Author+Year patterns, verify the matched raw file actually discusses the same paper — same author+year can mean different papers
- Do NOT add wikilinks to raw files in `sources:` frontmatter lines — those are YAML list entries, not prose
- When the same paper exists under multiple prefixes (e.g., `Hameury+2002+magneticVY.md` and `vy-Hameury+2002+VY_model.md` from different batch ingests), pick the one that matches the concept's primary batch — don't link both
- The `^[...]` provenance marker must come AFTER the paragraph's closing punctuation, on the same line as the last sentence
- **Orphan-detection regex must use `[^\]]+` not `[\w\-.+%() ]`** — filenames with `&` (e.g., `Warner&Citter1974`), `#`, `'`, and Unicode chars will be missed by restrictive character classes. This applies to both `[[raw/papers/([^\]]+\.md)]]` wikilinks and `^[raw/papers/([^\]]+\.md)]` provenance markers.
- **Frontmatter `sources:` are NOT body wikilinks** — when counting link coverage, only body wikilinks (`[[raw/papers/...]]`) and provenance markers (`^[raw/papers/...]`) count. Papers that only appear in frontmatter `sources:` lists but lack body wikilinks/provenance will show up as false orphans in coverage scans. Fix by adding body wikilinks, not by expanding the frontmatter list.

### 2a. Query Page Creation

When the user asks to save a Q&A, cross-paper comparison, or research question as a wiki page:

**Frontmatter:**
```yaml
---
title: Descriptive Title of the Question
created: YYYY-MM-DD
type: query
tags: [relevant, tags, from, taxonomy]
sources:
  - raw/papers/relevant-paper-1.md
  - raw/papers/relevant-paper-2.md
---
```

**Body structure (Chinese for domain questions, English for technical):**
1. `# Question Title` — clear, searchable
2. `## 问题` — the question in Chinese
3. `## 核心物理机制` — brief mechanism explanation (if physics-related)
4. `## 各文献结论（附原文）` — per-paper findings with **original English quotes** in blockquotes
   - Include full paragraph quotes, not paraphrases
   - Add brief Chinese commentary after each quote
   - Note the system type and q range for each paper
5. `## 跨文献对比` — comparison table (Paper | Method | System | q | Timescale | Dependency)
6. `## 关键张力与未解决问题` — contradictions between papers, unresolved issues
7. `## 对 [target system] 的启示` — implications for the user's research

**Rules:**
- Every factual claim must have a traceable paper reference
- Original quotes in English, commentary in Chinese
- Comparison tables are mandatory for cross-paper queries
- File path: `queries/<descriptive-slug>.md`
- Update index.md and log.md after creation

### 2b. Paper Reading Guide (导读)

When the user asks for a reading guide (导读) for a specific paper already in the wiki:

① **Read the full paper** from `raw/papers/` — do not skim or rely on abstract alone.
② **Check related wiki pages** — read concept pages that cite this paper to understand its context in the knowledge network.
③ **Write the reading guide in Chinese** with this structure:
   - **论文基本信息**：title, authors, journal, DOI
   - **核心问题**：what question does the paper try to answer?
   - **已有机制/背景**：brief review of prior work (表格形式 if many)
   - **核心创新**：the novel contribution, with key equations if applicable
   - **关键结果与预测**
   - **局限性与开放问题** — be explicit about assumptions the paper makes without proving
   - **在 wiki 知识网络中的位置**：ASCII diagram showing connections to other wiki pages
   - **建议阅读顺序**：which sections to read first and why
④ **Critically evaluate** — do not just summarize. Identify:
   - Unproven assumptions or logical gaps
   - Claims that lack numerical/observational verification
   - Comparisons with alternative mechanisms in the wiki
   - Whether the paper's claims have been cited/confirmed by later work
⑤ **Do NOT save the reading guide as a wiki page** — it is delivered directly to the user. If the user asks to save it, file under `queries/`.

**Pitfall:** The user values critical analysis over uncritical summarization. When a paper's argument has weak foundations (e.g., assumes a premise without deriving it from first principles), say so clearly rather than presenting it as established.

### 3. Lint

When the user asks to lint, health-check, or audit the wiki:

① **Orphan pages:** Find pages with no inbound `[[wikilinks]]` from other pages.
```python
# Use `scripts/verify-wikilinks.py` for automated link checking (concepts/ and queries/).
# For full orphan detection including raw/ references, use the diagnostic scan in §3.
import os, re
from collections import defaultdict
wiki = "<WIKI_PATH>"
# Scan all .md files in entities/, concepts/, comparisons/, queries/
# Extract all [[wikilinks]] — build inbound link map
# Pages with zero inbound links are orphans
```

② **Broken wikilinks:** Find `[[links]]` that point to pages that don't exist.

③ **Index completeness:** Every wiki page should appear in `index.md`. Compare
   the filesystem against index entries.

④ **Frontmatter validation:** Every wiki page must have all required fields
   (title, created, updated, type, tags, sources). Tags must be in the taxonomy.

⑤ **Stale content:** Pages whose `updated` date is >90 days older than the most
   recent source that mentions the same entities.

⑥ **Contradictions:** Pages on the same topic with conflicting claims. Look for
   pages that share tags/entities but state different facts. Surface all pages
   with `contested: true` or `contradictions:` frontmatter for user review.

⑦ **Quality signals:** List pages with `confidence: low` and any page that cites
   only a single source but has no confidence field set — these are candidates
   for either finding corroboration or demoting to `confidence: medium`.

⑧ **Source drift:** For each file in `raw/` with a `sha256:` frontmatter, recompute
   the hash and flag mismatches. Mismatches indicate the raw file was edited
   (shouldn't happen — raw/ is immutable) or ingested from a URL that has since
   changed. Not a hard error, but worth reporting.

⑨ **Page size:** Flag pages over 200 lines — candidates for splitting.

⑩ **Tag audit:** List all tags in use, flag any not in the SCHEMA.md taxonomy.

⑪ **Log rotation:** If log.md exceeds 500 entries, rotate it.

⑫ **Report findings** with specific file paths and suggested actions, grouped by
   severity (broken links > orphans > source drift > contested pages > stale content > style issues).

⑬ **Append to log.md:** `## [YYYY-MM-DD] lint | N issues found`

## Working with the Wiki

### Searching

```bash
# Find pages by content
search_files "transformer" path="$WIKI" file_glob="*.md"

# Find pages by filename
search_files "*.md" target="files" path="$WIKI"

# Find pages by tag
search_files "tags:.*alignment" path="$WIKI" file_glob="*.md"

# Recent activity
read_file "$WIKI/log.md" offset=<last 20 lines>
```

### Bulk Ingest (URLs or pasted text)

When ingesting multiple sources at once from URLs or pasted text, batch the updates:
1. Read all sources first
2. Identify all entities and concepts across all sources
3. Check existing pages for all of them (one search pass, not N)
4. Create/update pages in one pass (avoids redundant updates)
5. Update index.md once at the end
6. Write a single log entry covering the batch

### Batch Ingest from PDF Directory

When the user asks to ingest an entire directory of PDF files (flat or recursive):

**Step 0 — Scan and count.** Use `find` to list all PDFs (recursive by default):
```bash
find /path/to/papers -name "*.pdf" -type f | wc -l
```
If >100 PDFs, warn the user about extraction time and offer to proceed in chunks.

**Step 1 — Extract text from all PDFs.** Use a recursive `os.walk()` script with SHA256 deduplication to skip identical papers that appear in multiple subdirectories:

```bash
cd $WIKI && python3 << 'PYEOF'
import pymupdf, os, hashlib

base_dir = "/path/to/papers"
raw_dir = "raw/papers"
os.makedirs(raw_dir, exist_ok=True)

pdfs = []
for root, dirs, files in os.walk(base_dir):
    for f in files:
        if f.endswith('.pdf'):
            pdfs.append(os.path.join(root, f))
pdfs.sort()

seen_sha = set()
dupes = 0
for path in pdfs:
    doc = pymupdf.open(path)
    full_text = ""
    for page in doc:
        full_text += page.get_text()
    doc.close()
    sha = hashlib.sha256(full_text.encode()).hexdigest()
    if sha in seen_sha:
        dupes += 1
        continue
    seen_sha.add(sha)
    
    base = os.path.basename(path).replace('.pdf', '')
    raw = f"""---
source_url: file://{path}
ingested: YYYY-MM-DD
sha256: {sha}
---

{full_text}"""
    with open(f"{raw_dir}/{base}.md", 'w') as f:
        f.write(raw)

print(f"Extracted {len(seen_sha)} unique, {dupes} duplicates skipped")
PYEOF
```

- If pymupdf is not installed: `pip install pymupdf` (~25MB, no GPU needed)
- For scanned PDFs needing OCR, use `marker-pdf` instead (see `ocr-and-documents` skill)
- Files with 0 characters extracted are likely image-only or corrupted — flag them

**Multi-batch naming conventions:** When ingesting from multiple source directories into the same wiki (e.g., two research projects), use a prefix namespace on raw filenames to prevent collisions:
```bash
base = f"prefix-{os.path.basename(path).replace('.pdf', '')}"
# e.g., vy-Gansicke+1999+TTAri_low_state.md to distinguish VY Scl papers
```
The prefix should be short (2–10 chars) and unique per source. Use it consistently for all raw files from that batch. Concept pages reference the prefixed filenames.

**Step 1b — Create PDF symlinks.** For Obsidian access to original PDFs, create symlinks in `raw/papers/pdf/`:
```bash
mkdir -p raw/papers/pdf
cd raw/papers/pdf
for f in $(find /path/to/papers -name "*.pdf" -type f); do
    ln -sf "$f" "$(basename "$f")"
done
```
This makes the wiki vault self-contained — concept pages link to raw markdown, and the `pdf/` directory provides direct PDF access.

**Step 2 — Categorize papers by topic.** Scan first pages or filenames to group:
- Look for naming conventions (e.g., `Author+Year+Topic.pdf`)
- If papers are organized in subdirectories (e.g., `tidal instability/`, `outburst/`), the directory structure itself often encodes the topic hierarchy — use it
- Group by research theme (survey series, individual objects, reviews, methods)
- Identify non-domain files (e.g., chemistry papers in an astronomy directory)

**Step 3 — Expand SCHEMA.md** if the batch introduces a new subdomain:
- Add the subdomain to the Domain line
- Add new tag categories to the Tag Taxonomy BEFORE using any new tags
- **Pitfall:** When patching SCHEMA.md, watch for duplicate tag categories. If a patch accidentally creates duplicates (e.g., two `- Objects:` lines with the same content), remove them immediately.

**Step 4 — Design the concept page hierarchy.** For large batches:
- Create one **overview concept page** for the domain (e.g., `cataclysmic-variables.md`, `vy-scl-stars.md`)
- Create **sub-concept pages** for major themes (3–6 pages covering the batch)
- Do NOT create one page per paper — concept pages synthesize across sources
- When updating an existing concept page with new content from the batch (e.g., expanding `cv-superhumps.md` with NSH detail), preserve the existing structure and add a new subsection
- Ensure every new page has ≥2 `[[wikilinks]]` (cross-link between new pages, and link back to existing relevant pages)

**Step 5 — Update navigation.** Same as single ingest:
- Add new concept pages to `index.md` alphabetically
- Update "Total pages" count
- Write one log entry covering the entire batch (list pages created, schema updates, any extraction failures)

**Step 6 — Report.** Summarize: number of raw files saved, duplicates skipped, number of new concept pages, cross-links created, any problem files.

**Step 7 — Lint immediately after batch ingest.** Batch ingests commonly produce broken wikilinks and low-outbound-link pages (new concept pages often only cross-link to each other, missing existing pages). Run a full lint pass (see Lint section) immediately after updating index.md and log.md. Fix issues in this order: broken links → low outbound links → index completeness. Then update index.md and log.md with the fixes. This catches issues while context is fresh.

See `references/batch-pdf-ingest.md` for the full pymupdf extraction script with progress reporting and metadata collection.

### Archiving

When content is fully superseded or the domain scope changes:
1. Create `_archive/` directory if it doesn't exist
2. Move the page to `_archive/` with its original path (e.g., `_archive/entities/old-page.md`)
3. Remove from `index.md`
4. Update any pages that linked to it — replace wikilink with plain text + "(archived)"
5. Log the archive action

### Obsidian Integration

The wiki directory works as an Obsidian vault out of the box:
- `[[wikilinks]]` render as clickable links
- Graph View visualizes the knowledge network
- YAML frontmatter powers Dataview queries
- The `raw/assets/` folder holds images referenced via `![[image.png]]`

For best results:
- Set Obsidian's attachment folder to `raw/assets/`
- Enable "Wikilinks" in Obsidian settings (usually on by default)
- Install Dataview plugin for queries like `TABLE tags FROM "entities" WHERE contains(tags, "company")`

If using the Obsidian skill alongside this one, set `OBSIDIAN_VAULT_PATH` to the
same directory as the wiki path.

### Obsidian Headless (servers and headless machines)

On machines without a display, use `obsidian-headless` instead of the desktop app.
It syncs vaults via Obsidian Sync without a GUI — perfect for agents running on
servers that write to the wiki while Obsidian desktop reads it on another device.

**Setup:**
```bash
# Requires Node.js 22+
npm install -g obsidian-headless

# Login (requires Obsidian account with Sync subscription)
ob login --email <email> --password '<password>'

# Create a remote vault for the wiki
ob sync-create-remote --name "LLM Wiki"

# Connect the wiki directory to the vault
cd ~/wiki
ob sync-setup --vault "<vault-id>"

# Initial sync
ob sync

# Continuous sync (foreground — use systemd for background)
ob sync --continuous
```

**Continuous background sync via systemd:**
```ini
# ~/.config/systemd/user/obsidian-wiki-sync.service
[Unit]
Description=Obsidian LLM Wiki Sync
After=network-online.target
Wants=network-online.target

[Service]
ExecStart=/path/to/ob sync --continuous
WorkingDirectory=/home/user/wiki
Restart=on-failure
RestartSec=10

[Install]
WantedBy=default.target
```

```bash
systemctl --user daemon-reload
systemctl --user enable --now obsidian-wiki-sync
# Enable linger so sync survives logout:
sudo loginctl enable-linger $USER
```

This lets the agent write to `~/wiki` on a server while you browse the same
vault in Obsidian on your laptop/phone — changes appear within seconds.

## Wiki Maintenance

### Deduplication

When the user asks to find/remove duplicate papers in `raw/papers/`:

1. **Detect duplicates by SHA256** (in frontmatter) AND by body content (first 2000 chars).
2. **For each duplicate group**, decide which to keep:
   - Prefer `vy-` prefixed versions (canonical VY Scl namespace) over unprefixed duplicates
   - Prefer clean filenames over "copy 2" or long descriptive names
   - Keep both if they're genuinely different papers with identical empty extraction (SHA of empty string)
3. **Update all wiki page references** before deleting. Search all `concepts/`, `entities/`, `queries/`, `comparisons/` for both the filename and base name (without .md).
4. **PITFALL — prefix accumulation**: When replacing filename substrings with `replace()`, watch for self-referential replacements. If file `A.md` already contains references to `vy-A` and you replace `A → vy-A`, those `vy-A` references become `vy-vy-A`. **Fix**: after all replacements, scan for `vy-vy-` and `vy-vy-vy-` patterns and collapse them. Better: use targeted replacements on exact full filenames, not substrings.
5. **Verify after dedup**: re-run the full link audit (see below) to catch stale refs.

### Link Audit (Full)

When the user asks to audit/fix wiki links, or after batch operations:

1. **Broken page links**: `[[slug]]` pointing to non-existent pages
2. **Broken raw links**: `[[raw/papers/file.md]]` pointing to non-existent files
3. **Broken frontmatter sources**: `- raw/papers/file.md` in `sources:` pointing to non-existent files
4. **Broken provenance markers**: `^[raw/papers/file.md]` pointing to non-existent files
5. **Orphan pages**: pages with zero inbound `[[wikilinks]]` from other pages (index.md entries don't count)
6. **Low outbound links**: pages with < 2 outbound `[[wikilinks]]`
7. **Frontmatter completeness**: missing required fields (title, created, updated, type, tags)
8. **Prefix accumulation**: scan for `vy-vy-` or similar repeated prefixes in filenames

Fix order: broken links → orphans → low outbound → frontmatter → prefix cleanup. After fixing, update `log.md` and bump `updated:` dates on modified pages.

## Pitfalls

- **When renaming paper entries, coordinate all changes atomically.** A paper rename requires: (1) rename the md file, (2) rename the PDF file, (3) update frontmatter `source_url` and body PDF link in the md, (4) search the ENTIRE wiki (`search_files` for old filename pattern) for references in concept pages, queries, and other raw files, (5) fix all references. Missing any step leaves broken links. The old filename pattern must return zero results after the rename.
- **Respect the user's target format.** When the user asks to "fix a link" in Properties/frontmatter, they mean the YAML field itself — NOT adding a markdown link to the body. Adding body links when the user asked for frontmatter fixes wastes a round-trip and irritates the user. Ask for clarification if unsure: "Do you mean the frontmatter field or the body?"
- **Never assume all PDFs are in one directory.** When batch-ingesting from multiple source directories, the `source_url` in frontmatter reflects the ORIGINAL file location. Before doing any bulk path operations (relocating, copying, rewriting source_url), always check where symlinks actually point (`os.readlink()`). Blindly rewriting paths to a single directory corrupts provenance.
- **Use symlinks as ground truth for file locations.** The `raw/papers/pdf/` directory may contain symlinks pointing to various locations (e.g., `/Users/li/RCONMCV/Papers/` and `/Users/li/VY_Scl/Papers/...`). `os.readlink()` gives the actual path. Build a `pdf_filename → actual_path` mapping before any bulk source_url rewrite.
- **When reverting changes, verify per-file correctness.** Don't blanket-replace all files with the same path template. Each file may have had a different original value. Revert by reading the current symlink target or backup, not by assuming uniformity.
- **Distinguish theory from observation in EVERY synthesis.** When writing wiki claims, explicitly label: (1) theoretical predictions / simulations / models vs. (2) observational evidence / measured data. Never present a simulation result (e.g., "SPH predicts X") as if it were an observed fact. Use hedging language: "the model predicts...", "the simulation shows...", "this has not been observationally confirmed." The user will challenge you if you conflate these — and they are right to do so. **This is the single most important quality rule for scientific wiki synthesis.**
- **Do not generalize from a few systems to a class.** When only 1-2 well-studied systems show a phenomenon, write "observed in [System A] and [System B]" — never "often seen in [class]" or "common in [class]" or "many [class] show...". The words "often", "common", "many", "frequently" require systematic survey evidence. If no such survey exists, say so: "whether this is common across the class remains undetermined."
- **Verify classification before citing examples.** Before listing a system as an example of a class (e.g., "V603 Aql as a VY Scl star"), confirm it actually belongs to that class. Misclassifying a nova remnant as a novalike variable undermines the entire argument.
- **Never modify files in `raw/`** — sources are immutable. Corrections go in wiki pages.
- **Always orient first** — read SCHEMA + index + recent log before any operation in a new session.
  Skipping this causes duplicates and missed cross-references.
- **Always update index.md and log.md** — skipping this makes the wiki degrade. These are the
  navigational backbone.
- **Don't create pages for passing mentions** — follow the Page Thresholds in SCHEMA.md. A name
  appearing once in a footnote doesn't warrant an entity page.
- **Don't create pages without cross-references** — isolated pages are invisible. Every page must
  link to at least 2 other pages.
- **Frontmatter is required** — it enables search, filtering, and staleness detection.
- **Tags must come from the taxonomy** — freeform tags decay into noise. Add new tags to SCHEMA.md
  first, then use them.
- **Keep pages scannable** — a wiki page should be readable in 30 seconds. Split pages over
  200 lines. Move detailed analysis to dedicated deep-dive pages.
- **Index.md edits are delicate** — when adding a new entry to index.md, use `patch` with enough
  surrounding context to match uniquely. If the match string is too short or matches multiple
  lines, you risk replacing an adjacent entry instead of inserting before/after it. Always verify
  the index after editing: the entry list should grow, never shrink.
- **Ask before mass-updating** — if an ingest would touch 10+ existing pages, confirm
  the scope with the user first.
- **Rotate the log** — when log.md exceeds 500 entries, rename it `log-YYYY.md` and start fresh.
  The agent should check log size during lint.
- **Handle contradictions explicitly** — don't silently overwrite. Note both claims with dates,
  mark in frontmatter, flag for user review.
- **Every scientific claim needs a traceable reference.** When discussing astrophysics or any scientific domain, every factual claim must cite a specific paper (Author+Year, Journal, Volume, Page). Do not state physical facts, mechanisms, or observational results without attribution. The user considers unsourced claims unreliable. In wiki content this is enforced by `^[raw/papers/...]` provenance markers. In conversation, be equally rigorous — name the paper, not just the concept.

- **⛔ WIKI-FIRST RULE (non-negotiable).** When the user asks about any paper, concept, or astrophysics topic, ALWAYS search the wiki with `search_files` across the ENTIRE wiki FIRST — before ANY external source (ADS, arxiv, web search, browser). This is the single most common user correction. The wiki contains compiled, cross-referenced, critically analyzed knowledge. Jumping to external sources when the answer is already in the wiki wastes time, produces inferior answers, and frustrates the user. If you search external sources first and the user has to point out the paper is in the wiki, you have failed. Use `search_files` for author+year, title keywords, and key terms across ALL wiki directories. If the paper is in `raw/papers/`, read it from there — it may already have been critically analyzed in existing `queries/` or `concepts/` pages. Do this even for papers the user just casually asks about — assume it's a test of whether you know to check the wiki first.\n  - **PITFALL — `search_files` with `target="files"` uses GLOB, not regex.** `search_files` with `target="files"` matches filename globs — the `*` wildcard matches dots and hyphens, but `+` and `&` are literal characters. `Pearson.*2006` in filename mode will NOT match `vy-Pearson+2006+superhump_massratio.md` because glob treats `+` literally. Use `*Pearson*2006*` for filename searches. When in doubt, search by **content** first: `search_files(pattern="Pearson.*2006", target="content")` — content mode supports regex and finds papers regardless of filename prefix like `vy-`. Then verify the file exists by searching for the exact filename from the content match.\"files\"` uses GLOB, not regex.** `Pearson.*2006` matches a literal dot in glob, missing files like `vy-Pearson+2006+superhump_massratio.md`. Use `*Pearson*2006*` instead. When in doubt, search by **content** first (supports regex) with `search_files(pattern=\"Pearson.*2006\", target=\"content\", path=\"$WIKI\")` — this finds papers even when their filename has a prefix like `vy-`. Then verify the file exists by searching for the exact filename from the content match.
- **Pre-arxiv paper access strategies.** Many foundational CV papers (1980s–1990s) predate arXiv. Access strategies:
  1. **ADS article service**: `https://articles.adsabs.harvard.edu/pdf/<BIBCODE>` — works for most ApJ/AJ/MNRAS/PASP papers. Bibcode format: `1995PASP..107.1065K` (year+journal+volume+page+first-author initial).
  2. **Publisher DOI**: For PASP via UChicago Press: `https://doi.org/10.1086/<DOI_NUMBER>`. May have Cloudflare/CAPTCHA.
  3. **JSTOR**: Older PASP/ApJ articles sometimes available at `https://www.jstor.org/`.
  4. **Author pages**: Some authors host PDFs on personal/institutional pages.
  **Pitfall — NEVER guess bibcodes.** A wrong bibcode downloads a completely different paper from the same volume. Case study: `1995PASP..107..307P` is RX J19402-1025 (an AM Her binary), NOT the ER UMa paper. The correct ER UMa paper is Kato & Kunjaya (1995), **PASJ** 47, 163 — note different journal (PASJ not PASP), different volume, different page. Always verify: (1) check the ADS record or the paper's own reference list for the exact bibcode, (2) after downloading, extract and verify the first page content matches the expected paper. Also verify journal abbreviations — PASJ ≠ PASP ≠ PASA.
  **Pitfall — do not cite references from memory in conversation.** When discussing astrophysics, every factual claim must have a traceable reference (Author+Year, Journal, Volume, Page). The user will call out unsourced claims. If you cannot recall the exact citation, say so explicitly rather than stating the claim as bare fact. This applies to conversation, not just wiki content.

- **Permanent superhumps and ER UMa subclass.** See `references/cv-accretion-disk-dynamics.md` for the full entry. Key points:
  - Permanent superhumps = superhumps persisting outside outburst, characteristic of high-Ṁ nova-like variables (VY Scl high state), NOT dwarf novae (DIM prevents persistent eccentric disk).
  - ER UMa stars are SU UMa-type dwarf novae with very short supercycles (19–50 d), NOT permanent superhumps — their near-continuous superhumps arise from frequent superoutbursts, not a steady-state eccentric disk.
  - Core reference: **Kato & Kunjaya (1995), PASP, 107, 1065** — NOT Patterson et al. 1995 PASP 107 307 (that paper is about RX J19402-1025).

- **Label the nature of evidence in scientific wikis** — When synthesizing across papers, explicitly distinguish: (a) theoretical predictions / simulations, (b) observational evidence, (c) indirect inference. Never present a simulation result (e.g., "SPH models predict X") as if it were an observed phenomenon. Use hedging language: "the model predicts", "observations of [specific system] show", "this remains a theoretical prediction without direct observational confirmation". Users with domain expertise will catch and challenge any conflation. See `references/evidence-quality-checklist.md` for a detailed claim-classification framework and red-flag words.

See `references/montgomery-framework-assessment.md` for the full critical assessment of the Montgomery (2009–2012) four-paper framework: NSH phenomenology (MNRAS 2009a), precession theory via Earth-Moon-Sun analogy (ApJ 2009b), the "lift" disk tilt hypothesis (ApJ 2010), and the SPH attempt at natural tilt (ApJL 2012). Covers post-hoc reasoning, unrealistic parameters, category error in Bernoulli-to-disk analogy, lack of independent reproduction. Cite when discussing disk tilt origin mechanisms in CVs.

See `references/paper-ingestion-wiki-workflow.md` for the end-to-end workflow of ingesting a foundational paper into the wiki: OCR extraction, raw file creation, PDF management, concept/query page updates, cross-paper comparison table updates, and navigation updates — as demonstrated with Hirose+Osaki (1990) and Lubow (1992).
- **Do not generalize from a few well-studied systems** — Avoid "often", "common", "many", "typically" when the evidence base is a handful of objects. Instead, name the specific systems and note the sample size: "observed in TT Ari and MV Lyr (2 systems); whether this is common across the class lacks systematic survey evidence." Unquantified generalizations silently harden into accepted wiki fact and mislead downstream readers.
- **Never conflate hypothetical simulation scenarios with observed physics.** A paper may run a simulation with artificial initial conditions (e.g., "shut off mass transfer and see what happens") to demonstrate a mechanism's viability. This does NOT mean the scenario describes a real system's behavior. Case study: Murray (2000) showed that shutting off Ṁ allows disk expansion to 3:1 resonance — but VY Scl low states involve disk *disappearance*, not expansion. Always state what a simulation actually models vs. what happens in nature. When referencing simulation results, use framing like "the simulation demonstrates that X *can* happen under condition Y" — not "X happens in system Z."
- **Never modify raw file frontmatter `source_url` format without explicit user confirmation.** The `source_url` field in `raw/` files is the canonical, immutable reference to the original source. Do NOT change `file:///` absolute paths to relative paths, do NOT add markdown links to the body as a substitute. If the user says "fix links", **ask what specifically is broken and what format they want** before making any changes. Different users/editors have different link expectations — clarify first.
- **Deduplication: single-pass replacement to avoid prefix accumulation.** When renaming file references during dedup (e.g., `Bruch+2019.md` → `vy-Bruch+2019.md`), ensure the replacement is applied exactly once. Recursive replacement on already-updated content produces `vy-vy-vy-` prefixes. After dedup, search for accumulated prefix patterns (`vy-vy-`) and fix immediately.
- **Deduplication: same SHA does not mean same paper.** Empty extractions (0 characters) all hash to the SHA256 of empty string. Two files with identical empty SHA may be completely different papers that both failed extraction. Never auto-delete based on empty SHA — check if they're actually different papers.
- **SHA256 drift false positives during lint** — When parsing raw file frontmatter with `rcontent.split("---", 2)`, if the body text contains `---` (horizontal rules, code blocks, section separators), the split breaks and `parts[2]` is incomplete. This produces a false SHA256 mismatch. Use `yaml.safe_load_all()` or split on the first two `\n---\n` boundaries instead. If a lint pass reports many SHA256 mismatches on raw files that haven't been edited, suspect this parsing artifact first.

## Related Tools

[llm-wiki-compiler](https://github.com/atomicmemory/llm-wiki-compiler) is a Node.js CLI that
compiles sources into a concept wiki with the same Karpathy inspiration. It's Obsidian-compatible,
so users who want a scheduled/CLI-driven compile pipeline can point it at the same vault this
skill maintains. Trade-offs: it owns page generation (replaces the agent's judgment on page
creation) and is tuned for small corpora. Use this skill when you want agent-in-the-loop curation;
use llmwiki when you want batch compile of a source directory.
