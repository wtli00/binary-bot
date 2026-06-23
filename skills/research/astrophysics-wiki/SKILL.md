---
name: astrophysics-wiki
description: >-
  Manage the user's astrophysics CV/accretion disk wiki. Search, read,
  synthesize papers, update concept/query pages, add new papers from PDFs
  (ADS download + pymupdf extraction + markdown creation), and cross-link
  pages. Also covers assisting with the user's own draft manuscript
  sections (conclusions, abstracts, etc.). Triggered by any request
  involving wiki papers, wiki updates, paper synthesis, adding papers
  to the wiki, or working on the user's draft manuscripts.
---

# Astrophysics Wiki Management

The user maintains a specialized astrophysics wiki at `/Users/li/AI/CV/wiki/` focused on CVs (cataclysmic variables), SMBHs/AGNs, accretion disk instabilities, and high-redshift galaxies. The wiki uses interlinked markdown files patterned after Karpathy's llm-wiki structure.

## Wiki Structure

```
/Users/li/AI/CV/wiki/
├── concepts/          # Permanent knowledge pages (e.g., cv-superhumps.md)
├── queries/           # Investigative explorations (e.g., eccentric-disk-promotes-tilt.md)
├── raw/papers/        # Paper summaries (one .md per paper)
│   └── pdf/           # Source PDFs
└── log.md             # Chronological change log
```

**YAML frontmatter conventions:**
- `source_url: file:///absolute/path/to/pdf` — canonical; do NOT change format
- `ingested: YYYY-MM-DD` — date paper was added to wiki
- `sha256: <hash>` — PDF integrity
- `tags:` — hyphenated lowercase (e.g., `tilted-disk`, `cataclysmic-variable`)
- `sources:` — list of `raw/papers/<file>.md` referenced by this page
- `confidence: high|medium|low` — collective confidence in the page's claims
- `type: concept|query` — distinguishes knowledge pages from investigations

## Workflow 1: Adding a New Paper to the Wiki

### Step 1: Locate the PDF
- Check `/Users/li/AI/CV/wiki/raw/papers/pdf/` and `/Users/li/VY_Scl/Papers/` first
- If not found, try ADS: `curl -L -o "Author+Year_Journal_Vol_Page.pdf" "https://articles.adsabs.harvard.edu/pdf/BIBCODE"` (60s timeout)
- ADS bibcode format: `1975ApJ...198..383L`

### Step 2: Choose extraction method
- **ADS PDFs usually have embedded text** — try `pymupdf` (via `fitz`) first:
  ```bash
  python3 -c "
  import fitz
  doc = fitz.open('/path/to/pdf')
  text = '\n'.join([page.get_text() for page in doc])
  with open('raw.txt', 'w') as f: f.write(text)
  print(f'Total chars: {len(text)}')
  "
  ```
- Only use `/tmp/marker_venv/bin/marker_single` for **scanned PDFs without embedded text** (rare for ADS downloads)
- Verify: `file "/path/to/pdf"` shows page count; `fitz` extraction confirms text quality

### Step 3: Calculate SHA256
```bash
sha256sum "/path/to/pdf"
```

### Step 4: Create the markdown file
- Path: `/Users/li/AI/CV/wiki/raw/papers/Author+Year_Journal_Vol_Page.md`
- Frontmatter: source_url, ingested (today's date), sha256, tags
- Body: Full title, authors, journal citation, structured summary with sections
- Use `write_file` tool (NOT terminal echo) to create the markdown

### Step 5: Cross-link
- Add the new paper to `sources:` frontmatter of any concept/query pages that should reference it
- Consider whether the new paper warrants a mention in the body text of those pages

## Workflow 2: Synthesizing Multiple Papers into Wiki Pages

When asked to integrate papers into a coherent narrative or update wiki content:

### Step 1: Read all relevant papers
- Use `search_files` with `target=content` across the wiki to find all mentions
- Use `terminal ls | grep` to find paper files by name
- Read ALL relevant papers before synthesizing (don't build from partial knowledge)

### Step 2: Build the narrative framework
- Identify the logical structure connecting the papers (e.g., chronological, causal chain, question-answer)
- Clearly distinguish:
  - **Evidence** (observed, simulated, measured) from **inference** (interpretation, extrapolation)
  - **Established results** from **hypotheses/proposals**
  - **What a paper actually proved** from **what it claimed to prove**
- Flag where logic rests on unproven premises

### Step 3: Update wiki pages
- Target the most appropriate page first (usually the query or concept page most directly relevant)
- Use `patch` with `mode=replace` for large section replacements
- Use `patch` with `mode=update` for line-level edits in frontmatter
- Always update `updated:` date in frontmatter
- Add missing sources to `sources:` frontmatter lists

### Step 4: Ensure cross-linking
- After updating a page, check related pages for stale references
- Update cross-references in concept pages that mention the topic

## Workflow 3: Answering Specific Questions About Papers

When asked "what does §X of paper Y say" or similar:

1. Read the specific section directly from the raw markdown file (use `read_file` with appropriate offset)
2. Index the answer to the original text — quote verbatim and cite line numbers
3. Distinguish what the text literally says from what it implies
4. If the paper cites another paper for a claim, verify the citation's actual content when feasible

## Workflow 4: Detailed Paper Summary with Original Citations

When asked "这篇文章说了什么？详尽回答，论点要附带引用原文论据" (or similar requests for exhaustive paper summaries):

The user frequently requests detailed paper reviews where **every analytical claim must cite the original text with line numbers**. This is distinct from Workflow 3 (specific questions) and Workflow 2 (multi-paper synthesis). The output is a structured, comprehensive single-paper analysis.

### Steps

1. **Read the full wiki raw page** — use `read_file` with progressive offsets until all content is covered. The wiki raw page contains the complete paper text.
2. **Check concept pages** that reference this paper — `search_files` for the paper filename across `/Users/li/AI/CV/wiki/concepts/` and `/Users/li/AI/CV/wiki/queries/` to find how the paper is positioned in the wiki's knowledge framework.
3. **Structure the output** with these sections (adapt as needed):
   - Full title, authors, journal citation
   - Research motivation (what gap does this fill?)
   - Methodology (equations, simulations, parameters)
   - Core results (with original text quotes and line numbers)
   - Assumptions and limitations (what does the paper rest on?)
   - Astrophysical applications
   - Connection to the user's research (J0727, VY Scl, tilted disks)
4. **Quote original text** for every key claim — format: `> "exact quote from paper" (第XYZ行)`
5. **Include equations** with their physical meaning explained
6. **Build comparison tables** when summarizing multiple related papers
7. **Connect to user's J0727 research** at the end — but be precise about what the paper does/does not say about the user's specific system. Avoid over-reaching.

### Pitfall: "Tear/tear up/breaking" is ambiguous — always identify which mechanism

The terms "tear", "tear up", "breaking", and "tearing" are used for at least THREE distinct physical mechanisms in the literature:
1. **Differential precession tearing** (Nixon et al.) — precession torque > viscous torque → rings
2. **Thermal-viscous gap formation** (Kimura thesis, §5.6.3) — low viscosity in cool state + angular momentum mismatch from mass input → vacuum region → disk tries to split. This is colloquial "tear up", NOT physical disc tearing. Kimura encountered this as a numerical difficulty, not a physical prediction.
3. **Warp-induced breaking** (Held & Ogilvie 2025) — shocks from warp sloshing → gaps (wave-like regime only, α < H/R)

When encountering "tear" in a paper, determine WHICH mechanism before drawing conclusions. See `references/tearing-terminology-ambiguity.md` for the full taxonomy with diagnostic criteria.

### Pitfall: Don't declare mechanisms incompatible without checking timescales

When comparing a theoretical mechanism to observations, **always check the natural timescale predictions** before concluding incompatibility. Example: Lubow 1992 predicts λ_i ≈ 0.02 λ_e (tilt grows at 2% of eccentricity rate). An observed delay of hundreds of days between PSH (eccentricity) and NSH (tilt) is **consistent** with this ratio — not evidence against it. The instinct to say "the delay rules out mechanism X" is often wrong when the mechanism naturally produces delayed onset.

### Pitfall: Distinguish "not predicted by" from "contradicted by"

- **Don't assume tilt enhances accretion** — Most literature (Kimura thesis, V603 Aql/Suleimanov+2004, Sun+2023) associates disk tilt with enhanced inner disk accretion and brightening. But J0727 shows the OPPOSITE: NSH (tilt) accompanies disk collapse and dimming. When analyzing tilt effects, always check whether the specific system's behavior matches or contradicts the standard "tilt → enhanced accretion" picture. The discrepancy may indicate a new mechanism or an extreme parameter regime.
- **Distinguish "not predicted by" from "contradicted by"** — A theory that doesn't predict an observed feature is NOT the same as a theory contradicted by it. Lubow 1992 predicts tilt growth but not the subsequent disk collapse. This doesn't mean Lubow 1992 is wrong — it means the collapse requires additional physics beyond what Lubow 1992 addresses.

### Pitfall: When user asks to search both wiki AND web, actually do both

When the user says "搜索网络和wiki库" (search web and wiki), they expect results from BOTH sources. Do NOT get bogged down in exhaustive wiki searches and then run out of steam before doing web searches. The workflow should be:
1. Quick wiki `search_files` for relevant patterns (limit to key terms, don't exhaustively grep every variant)
2. **Immediately pivot to web search** using arXiv browser search, Semantic Scholar API, or other available tools
3. Present results from BOTH sources, clearly labeled as wiki vs web findings
4. If web search tools are rate-limited or blocked (Google Scholar, Semantic Scholar 429), try alternative routes: arXiv search page via browser, ADS API if token available, or different keyword combinations

The user considers wiki-only results incomplete when they explicitly asked for web search too. This is a workflow correction from the 2026-05-27 session where the user said "你给的都是wiki里的结果，网络搜索没有相关的证据吗？"

## Critical Analysis Conventions

The user expects rigorous analysis that:
- **Distinguishes phenomenological description from physical mechanism** — "disk A tilts when condition B" ≠ "B causes tilt"
- **Flags circular reasoning** — e.g., "after the disk tilted, the flow was asymmetric, therefore asymmetry caused the tilt" is post-hoc ergo propter hoc
- **Identifies category errors** — applying engineering concepts (airfoil lift) to astrophysical fluids without justifying the analogy
- **Verifies citations against their sources** — when Paper A cites Paper B for claim X, check whether Paper B actually supports claim X. Many citations are loose or misattributed (e.g., Montgomery 2010 citing Lubow & Shu 1975 for "asymmetric stream-disk orientation creating angle of attack" — Lubow & Shu only established the stream exit angle in the orbital plane, not vertical asymmetry). The user values catching these.
- **Distinguishes in-plane from out-of-plane geometry** — many accretion disk arguments involve angles (stream injection angle, tilt angle, disk opening angle). Explicitly state which plane an angle is measured in. Orbital-plane geometry (e.g., Lubow & Shu 1975 θ_s) ≠ vertical asymmetry (e.g., over/under disk flow). Conflating them is a common category error the user watches for.
- **Checks parameter realism** — q, α, particle count, ṁ must be in the physical range for the system class under study
- **Tracks independent reproduction** — a single-author result unreproduced for 10+ years is NOT established
- **Provides a verdict table** for multi-paper frameworks: which components are solid, which are speculative, which are likely wrong
- **Quotes original text** when precision matters — use `read_file` with line offsets to find exact wording

## Tools and Patterns

### ADS PDF download
```bash
curl -L -o "output.pdf" "https://articles.adsabs.harvard.edu/pdf/BIBCODE" --max-time 60
```

### Text extraction from PDF with embedded text
```bash
python3 -c "
import fitz
doc = fitz.open('/path/to/pdf')
text = '\n'.join([page.get_text() for page in doc])
with open('/tmp/raw.txt', 'w') as f: f.write(text)
"
```

### Text extraction fallback: pdftotext (poppler)
When pymupdf/fitz is not installed (common on macOS where `pip install pymupdf` conflicts with system libraries, or in fresh environments), use pdftotext:
```bash
pdftotext -layout /path/to/input.pdf /tmp/output.txt
```
pdftotext is part of poppler-utils (`brew install poppler` on macOS). The `-layout` flag preserves physical layout, which works well for arXiv and ADS PDFs. Output is plain ASCII — equations and special characters may be garbled but body text is reliable. After extraction, use `read_file` with `offset`/`limit` to read the text in chunks. Verify with `wc -l /tmp/output.txt` that the text is substantial (1000+ lines for a 10+ page paper).

### Wiki patch for large section replacement
Use `mode=replace` in the `patch` tool. Ensure `old_string` is unique — include surrounding context lines. For very large replacements, the `old_string` should match exactly from beginning to end of the section being replaced.

### Wiki patch for frontmatter updates
Use `mode=update` or `replace` for adding/removing sources or updating dates.

### search_files for wiki content
```bash
# Find all mentions of a paper/author across wiki
search_files path=/Users/li/AI/CV/wiki pattern="Author.*Year" target=content

# Find files by name
search_files path=/Users/li/AI/CV/wiki/raw/papers pattern="author" target=files
```
Note: `search_files` with `target=files` uses **glob patterns**, not regex. `Osaki` matches a file literally named `Osaki` — use `*Osaki*` to find files whose names contain "Osaki". When in doubt, fall back to `terminal ls | grep -i` with a substring. Example: `ls /Users/li/AI/CV/wiki/raw/papers/ | grep -i osaki`.

### Parallel paper ingestion with delegate_task
When adding multiple papers at once, use `delegate_task` with parallel subagents (one per paper) to save time. Each subagent:
1. Navigates to ar5iv HTML page
2. Extracts full text via `browser_console`
3. Creates wiki .md file with structured summary
4. Returns success/failure

After all subagents complete:
1. Download PDFs via `curl` from `export.arxiv.org`
2. Verify PDFs: `file <pdf>` (check page count) + compare file size (~500KB–7MB for 10-page paper)
3. Compute sha256 and update frontmatter in wiki entries
4. Update concept pages' `sources:` frontmatter to include new papers

This pattern was used successfully for Murray & Armitage 1998 + Held & Ogilvie 2025 (2026-05-27 session).

## Pitfalls

- **Don't redirect markxiv.org URLs to arxiv.org** — the user said to navigate to the exact URL (this is in memory, but worth reinforcing)
- **markxiv.org may return HTTP 429** (rate-limited by arXiv upstream). When this happens, do NOT keep retrying markxiv — go directly to `curl -sL -o /tmp/ID.pdf "https://arxiv.org/pdf/ARXIV_ID"` for the PDF, then extract with pdftotext. This worked for 2606.12532v1 (2026-06-17 session).
- **Wiki-first rule** (from memory): ALWAYS `search_files` across wiki FIRST before searching external sources for any paper question
- **Don't change source_url format** — absolute `file:///` paths are correct and canonical
- **Don't confuse Montgomery's two 2009 papers** — MNRAS 394, 1897 (NSH atlas/source) ≠ ApJ 705, 603 (retrograde precession theory). Always disambiguate with "2009a" and "2009b".
- **Don't trust a citation without verifying**: when a paper cites another paper for a specific claim, and the user questions that claim, retrieve and read the cited paper. Citations in astrophysics are often loose — a paper may cite a source for something the source never actually established (e.g., Montgomery 2010 → Lubow & Shu 1975). Catching this is a high-value signal for the user.
- **Don't use execute_code for pymupdf** — the sandbox may not have fitz; use `terminal python3 -c "..."` instead
- **Paper analysis without wiki ingestion**: When the user asks about a paper not yet in the wiki, download from arXiv (`curl -sL -o /tmp/ID.pdf "https://arxiv.org/pdf/ID"`), extract text, and analyze directly. Don't assume every paper analysis request implies wiki ingestion — the user may just want a quick synthesis. The analysis should still follow the rigor standards (distinguish evidence from inference, flag unproven premises, cross-reference with wiki knowledge).
### Extracting text from Nature and other journal HTML pages

When a paper is behind a journal paywall but accessible on-screen (Nature, Nature Astronomy, etc.), use `browser_console` with chunked `.innerText`:

1. Navigate browser to the article URL
2. Dismiss cookie/privacy dialogs (click "Reject optional cookies")
3. Extract in chunks: `document.querySelector('article').innerText.substring(0, 5000)`, then `.substring(5000, 12000)`, etc.
4. Adjust chunk sizes based on article length — Nature Astronomy articles are typically 15,000–45,000 chars
5. The `.innerText` preserves paragraph structure and line breaks; equations may be garbled
6. If `document.querySelector('article')` returns null, try `document.querySelector('main')` or inspect the page to find the right container
7. This technique was used for Aydi+2026 Nature Astronomy 10, 271 (2026-06-17 session)

### ar5iv HTML fallback when PDF download fails
When arxiv PDF downloads time out (common with `curl` to `arxiv.org/pdf/`), use the ar5iv HTML version as a fallback:
1. Navigate browser to `https://ar5iv.labs.arxiv.org/html/ARXIV_ID` (e.g., `astro-ph/9809125` or `2511.18655`)
2. Extract full text via `browser_console`: `document.querySelector('article').innerText`
3. For very long papers, extract section by section using `document.querySelectorAll('section')` or by scrolling and extracting subsections
4. Create wiki markdown from extracted text — equations may be in MathML and need manual conversion to LaTeX
5. This technique was used successfully for Murray & Armitage 1998 and Held & Ogilvie 2025 in the 2026-05-27 session

**ar5iv may redirect back to arxiv.org for very new papers** (submitted within days). ar5iv needs time to process new submissions. For papers less than ~1 week old, skip ar5iv and go directly to `curl` PDF download + pdftotext extraction. This happened with 2606.12532v1 (submitted 2026-06-10, ar5iv redirect on 2026-06-17).

### Old papers (pre-1990s) are rarely on arXiv — go straight to ADS for download
- **Table extraction from raw PDF text is unreliable** — ADS PDFs preserve text but table formatting is garbled. Use the abstract and body text for key numerical results.

### PDF download quality control
When downloading PDFs from arxiv, **always verify the file is complete**:
1. Check `file <pdf>` — should report valid PDF with correct page count
2. Compare file size: a 10-page paper should be ~500KB–7MB (not ~1.5MB for a 10-page paper with figures)
3. If truncated, re-download with `--retry 3 --retry-delay 5` and longer timeout (120s+)
4. The `export.arxiv.org` endpoint is sometimes more reliable than `arxiv.org` for PDF downloads
5. After re-download, update sha256 in the wiki entry frontmatter

**DOI → arXiv ID mapping is unreliable.** When you have a DOI (e.g., 10.3847/1538-4357/abc3bb) and want to find the arXiv version, do NOT assume `curl https://arxiv.org/pdf/<anything derived from DOI>` will work. DOIs often map to wrong or unrelated arXiv IDs. Instead, use the arXiv API search with author names + publication year + journal:
```bash
curl -sL "https://export.arxiv.org/api/query?search_query=au:LastName+AND+all:Journal+AND+all:Year&max_results=5"
```
Then download using the verified arXiv ID. Example: Aydi+2020b (DOI 10.3847/1538-4357/abc3bb) → actual arXiv ID is 2010.07481; Aydi+2024 (DOI 10.1093/mnras/stad3342) → actual arXiv ID is 2309.07097.

### Wiki paper ingestion from arxiv (no local PDF)
When adding a paper that only exists on arxiv (not in local PDF collections):
1. Try `curl` download from `https://export.arxiv.org/pdf/ARXIV_ID` first
2. If that fails/times out, use **ar5iv HTML** as text source: `https://ar5iv.labs.arxiv.org/html/ARXIV_ID`
3. Extract text via `browser_console`: `document.querySelector('article').innerText`
4. For long papers, use `delegate_task` with two parallel subagents: one per paper
5. Each subagent: navigates to ar5iv → extracts text → writes wiki .md file
6. After subagents complete: verify PDF downloaded, update source_url to local path, compute sha256
7. Update concept pages' `sources:` frontmatter to include the new paper

## Reference Files

- `references/figure-band-identification.md` — Diagnostic workflow for determining which SDSS filter/band was used in a paper figure when the caption doesn't specify. Steps: search paper text → check predecessor paper → extract figure from PDF → PIL RGB channel analysis → apply SDSS convention knowledge.
- `references/montgomery-framework-and-psh-nsh-transitions.md` — Critical analysis of Montgomery's four-paper framework (2009–2012), verification of Montgomery 2010's citation of Lubow & Shu 1975, and comparison of PSH↔NSH transition paths in J0727 vs V603 Aql (Suleimanov+2004).
- `references/disk-tearing-paper-cluster.md` — Synthesis of Larwood+1996, Nixon+2013, Doğan+2015 on tidally induced warping/breaking/tearing. Comparison table, key equations, and connection to J0727 observations.
- `references/disk-tilt-collapse-search.md` — Literature search results for "disk tilt → collapse" mechanism. No direct evidence found; documents indirect evidence (Kimura tilted-disk thermal-viscous instability, V603 Aql as counter-example, Kozai-Lidov oscillations). Key tension: most literature associates tilt with enhanced accretion, but J0727 shows tilt accompanying collapse.
- `references/dogan2015-j0727-physical-argument.md` — Complete physical argument chain for why Doğan+2015 disc tearing is viable for J0727 with q=0.3. Key: disc reaches 3:1 resonance at 0.46a (high α), R_break ≈ 0.35a < R_disc → tearing possible. Even without full tearing, θ=60° case shows eccentricity-driven enhanced dissipation → collapse.
- `references/cv-disc-parameters.md` — Quick-reference for CV accretion disk parameters: α (hot: 0.1–0.3, cold: 0.02–0.04) and H/R (0.02–0.05 standard, 0.1 upper bound). All values cited from wiki papers. Use when parameterizing CV disc models or checking physical realism.
- `references/3to1-resonance-and-q03.md` — 3:1 resonance radius (r ≈ 0.46a), mass ratio constraint (q < 0.25 standard), and how high α enables disc to reach resonance at q ≈ 0.3. Key for understanding why J0727 (q=0.3) shows PSH and for evaluating Doğan+2015 applicability.
- `references/cv-disk-logic-pitfalls.md` — Checklist of five recurring logic errors in CV accretion disk paragraphs: TTI/DIM misapplied to persistent high-state disks, observational timescales conflated with theoretical predictions, "transition" vs "coexistence/co-evolution" confusion, Montgomery lift false equivalence, and undefined phase labels. Consult when user asks to polish or logic-check CV disk text.
- `references/nova-physics-primer.md` — Comprehensive primer on nova physics: ejection mechanisms (impulsive/wind/CE), degenerate vs non-degenerate H envelopes (why slow novae simmer), spectral phase evolution (He/N→Fe II→He/N→Nebular, Aydi+2020b,+2024), Fe opacity bump physics (Shen & Quataert 2022), photosphere vs shell distinction, Fabian & Pringle (1977) spiral density pattern & period shift, Roche lobe L2/L3 plumes. Use when discussing nova spectral evolution, ejection mechanisms, or interpreting nova lightcurve periodicities. Distinction from standard TTI (persistently hot disk, no thermal outbursts). Naming conventions and key physical chain documented.
- `references/psh-emergence-novalikes.md` — Observational gap: PSH emergence "from nothing" has never been observed in novalikes or VY Scl stars. Covers what HAS been seen (permanent vs transient superhumpers, PSH↔NSH mode switching, theoretical predictions), why emergence remains unobserved (Smith+2007 eccentricity growth timescales), and contrast with DNe. Key references: Bruch+2019/2023, Patterson+1997/2005, Skillman+1998, Murray+2000.
- `references/draft-manuscript-assistance.md` — Workflow for writing sections of the user's own draft papers: extract full draft PDF, inventory sentences from abstract/intro to avoid, draft 2–3 alternatives with different emphases, and apply to LaTeX source after user approval.
- `references/nova-common-envelope-and-slow-rise.md` — Nova common-envelope interaction (Shen & Quataert 2022 framework), nova shell vs photosphere distinction (Fabian & Pringle 1977), observational discriminants between dwarf-donor slow novae and symbiotic eruptions, and the Sokolovsky+2026 + Aydi+2026 complementary evidence chain. Compiled 2026-06-17.
- `references/nova-spectral-evolution-and-ejection.md` — Nova spectral phase taxonomy (Aydi+2024: Early He/N → Fe II → Late He/N → Nebular) and the physics driving each phase; the multiple-outflow picture (Aydi+2020b, 12-nova sample); the three ejection mechanisms (impulsive/wind/CE) and how degeneracy determines which operate; CE configuration vs. CE interaction distinction; PGIR22akgylf key physics connections. Compiled 2026-06-20.

## Scripts

- `scripts/plot_roche_lobe.py` — Generate Roche equipotential diagram with L1, L2, L3 Lagrange points and outflow plumes. Requires numpy, matplotlib, scipy. Usage: `python3 scripts/plot_roche_lobe.py [q] [output_path]`. Default q=1.0, output to `/Users/li/AI/CV/roche_lobe_L2_L3.png`.
- `scripts/plot_spiral_pattern.py` — Generate Fabian & Pringle (1977) spiral density pattern + scattering surface two-panel diagram showing period shift mechanism. Requires numpy, matplotlib. Usage: `python3 scripts/plot_spiral_pattern.py [output_path]`. Default output to `/Users/li/AI/CV/spiral_density_scattering_surface.png`.
