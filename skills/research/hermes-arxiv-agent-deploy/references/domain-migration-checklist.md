# Domain Migration Checklist

When repurposing `hermes-arxiv-agent` from one research domain to another, follow this checklist systematically. The old domain's fingerprints are scattered across 10+ files.

## Step 1: Update search_keywords.txt

Edit the arXiv query. The file stores URL-encoded queries.

Example — switching from LLM quantization to astrophysics (CVs, accretion binaries, tilted disks):
```
%28all:%22cataclysmic+variables%22+OR+%28all:accretion+AND+all:binary%29+OR+%28%28all:tilt+OR+all:tilted+OR+all:elliptical%29+AND+all:disk%29%29+AND+%28cat:astro-ph.SR+OR+cat:astro-ph.EP+OR+cat:astro-ph.HE%29
```

**Pitfall**: `monitor.py` applies `urllib.parse.quote()` to this file's content. If the file already contains `%`-encoded sequences, they get double-encoded. Either store raw keywords or fix the code to skip encoding when `%` is present.

## Step 2: monitor.py

| Location | What to change |
|----------|---------------|
| Line 4 (docstring) | Domain description |
| `load_search_keywords()` default fallback | Fallback query string |
| `MAX_RESULTS` | Set appropriately (50 for broad astro topics, 10 for narrow CS topics) |
| `ARXIV_API` / `ARXIV_API_ALT` | Remove duplicate — they're the same URL |
| `download_pdf()` MD tag generation | Hardcoded tags like `"TDE"` must match new domain |
| `main()` feishu_msg | "未发现新的 LLM 量化论文" → new domain |

## Step 3: reextract_affiliations.py

This file has 4 domain-specific keyword sets:

### ORG_KEYWORDS
Institution names used to identify affiliation lines. CS/AI version has Google, Microsoft, DeepMind, etc. Replace with domain-appropriate institutions.

For astrophysics:
- Observatories: ESO, STScI, Keck, Gemini, VLA, ALMA
- Space agencies: NASA, ESA, JAXA
- Research orgs: Max-Planck (MPA/MPIA/MPE), CfA, NAOC, CAS
- Universities known for the domain: Caltech, MIT, Leiden, etc.

### AFFILIATION_HINTS
Substrings that signal a line is an affiliation. CS has "artificial intelligence", "informatics", "robotics". Replace with domain terms (e.g., "astronomy", "astrophysics", "observatory", "stellar", "galactic").

### BAD_LINE_PATTERNS
Regex patterns to reject non-affiliation lines. CS-specific ones like `r"\bbenchmark\b"` and `r"\baccuracy\b"` won't hurt but are useless for astro. Add domain-relevant noise: `r"\baccepted\b"`, `r"\breceived\b"`, `r"\bkeywords?\b"`, `r"\bcorresponding author\b"`.

### KNOWN_SUFFIXES
CamelCase-splitting hints. Add domain suffixes like "Observatory", "Telescope", "Astrophysics".

## Step 4: Cron prompt templates

Both `cronjob_prompt.txt` and `cronjob_prompt.pages.txt` contain institution examples in the affiliation extraction instructions:
```
- 如无清晰脚注，再匹配常见机构名（ESO、NASA、STScI、Max-Planck、MIT、Caltech、NAOC、CAS 等）
```

Update these to match the new domain's common institutions.

## Step 5: Documentation files

| File | Field |
|------|-------|
| `README.md` | Project description (line 1), default topic mention (near end) |
| `AGENT_SKILL.md` | "The repository defaults to monitoring..." and "the default query in search_keywords.txt targets..." |
| `AGENTS.md` | Project Purpose section, default topic |
| `viewer/README.md` | Title (line 1) |

## Step 6: Optional promotional copy

If `ZHIHU_ARTICLE.md` or `XIAOHONGSHU_POST.md` exist, update domain references there too. These are user-facing promotional articles.

## Step 7: Verify

```bash
cd PROJECT_DIR
grep -rn "OLD_DOMAIN_KEYWORD" --include="*.py" --include="*.md" --include="*.txt" | grep -v ".git" | grep -v "feishu_msg.md"
```

`feishu_msg.md` is a historical log of past Feishu messages — leave it untouched regardless of old domain references.

## Common Pitfalls

1. **Forgetting the fallback keyword in monitor.py**: `load_search_keywords()` has a `default_keywords` fallback that still uses the old domain even after `search_keywords.txt` is updated. If the keywords file is ever empty/missing, the old domain query silently takes over.

2. **Hardcoded tags in MD download**: `monitor.py` generates frontmatter tags for downloaded markxiv.org MD files. Tags like `"TDE"` are hardcoded outside any config, easy to miss.

3. **reextract_affiliations.py is a standalone batch script**: It has hardcoded `TARGET_ROW_START` and `TARGET_ROW_END` (e.g., 52-201). This is specific to the current Excel state, not domain-related, but worth noting when re-running.

4. **Double check MAX_RESULTS**: The appropriate value depends on the domain. Broad topics (astrophysics) may return many papers and need 50. Narrow topics (specific ML technique) may be fine with 10-20.
