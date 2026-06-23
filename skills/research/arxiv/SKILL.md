---
name: arxiv
description: "Search arXiv papers by keyword, author, category, or ID."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Research, Arxiv, Papers, Academic, Science, API]
    related_skills: [ocr-and-documents]
---

# arXiv Research

Search and retrieve academic papers from arXiv via their free REST API. No API key, no dependencies — just curl.

## Quick Reference

| Action | Command |
|--------|---------|
| Search papers | `curl "https://export.arxiv.org/api/query?search_query=all:QUERY&max_results=5"` |
| Get specific paper | `curl "https://export.arxiv.org/api/query?id_list=2402.03300"` |
| Read abstract (web) | `web_extract(urls=["https://arxiv.org/abs/2402.03300"])` |
| Read full paper (PDF) | `web_extract(urls=["https://arxiv.org/pdf/2402.03300"])` |

## Searching Papers

The API returns Atom XML. Parse with `grep`/`sed` or pipe through `python3` for clean output.

### Basic search

```bash
curl -s "https://export.arxiv.org/api/query?search_query=all:GRPO+reinforcement+learning&max_results=5"
```

### Clean output (parse XML to readable format)

```bash
curl -s "https://export.arxiv.org/api/query?search_query=all:GRPO+reinforcement+learning&max_results=5&sortBy=submittedDate&sortOrder=descending" | python3 -c "
import sys, xml.etree.ElementTree as ET
ns = {'a': 'http://www.w3.org/2005/Atom'}
root = ET.parse(sys.stdin).getroot()
for i, entry in enumerate(root.findall('a:entry', ns)):
    title = entry.find('a:title', ns).text.strip().replace('\n', ' ')
    arxiv_id = entry.find('a:id', ns).text.strip().split('/abs/')[-1]
    published = entry.find('a:published', ns).text[:10]
    authors = ', '.join(a.find('a:name', ns).text for a in entry.findall('a:author', ns))
    summary = entry.find('a:summary', ns).text.strip()[:200]
    cats = ', '.join(c.get('term') for c in entry.findall('a:category', ns))
    print(f'{i+1}. [{arxiv_id}] {title}')
    print(f'   Authors: {authors}')
    print(f'   Published: {published} | Categories: {cats}')
    print(f'   Abstract: {summary}...')
    print(f'   PDF: https://arxiv.org/pdf/{arxiv_id}')
    print()
"
```

## Search Query Syntax

| Prefix | Searches | Example |
|--------|----------|---------|
| `all:` | All fields | `all:transformer+attention` |
| `ti:` | Title | `ti:large+language+models` |
| `au:` | Author | `au:vaswani` |
| `abs:` | Abstract | `abs:reinforcement+learning` |
| `cat:` | Category | `cat:cs.AI` |
| `co:` | Comment | `co:accepted+NeurIPS` |

### Boolean operators

```
# AND (default when using +)
search_query=all:transformer+attention

# OR
search_query=all:GPT+OR+all:BERT

# AND NOT
search_query=all:language+model+ANDNOT+all:vision

# Exact phrase
search_query=ti:"chain+of+thought"

# Combined
search_query=au:hinton+AND+cat:cs.LG
```

## Sort and Pagination

| Parameter | Options |
|-----------|---------|
| `sortBy` | `relevance`, `lastUpdatedDate`, `submittedDate` |
| `sortOrder` | `ascending`, `descending` |
| `start` | Result offset (0-based) |
| `max_results` | Number of results (default 10, max 30000) |

```bash
# Latest 10 papers in cs.AI
curl -s "https://export.arxiv.org/api/query?search_query=cat:cs.AI&sortBy=submittedDate&sortOrder=descending&max_results=10"
```

## Fetching Specific Papers

```bash
# By arXiv ID
curl -s "https://export.arxiv.org/api/query?id_list=2402.03300"

# Multiple papers
curl -s "https://export.arxiv.org/api/query?id_list=2402.03300,2401.12345,2403.00001"
```

## BibTeX Generation

After fetching metadata for a paper, generate a BibTeX entry:

{% raw %}
```bash
curl -s "https://export.arxiv.org/api/query?id_list=1706.03762" | python3 -c "
import sys, xml.etree.ElementTree as ET
ns = {'a': 'http://www.w3.org/2005/Atom', 'arxiv': 'http://arxiv.org/schemas/atom'}
root = ET.parse(sys.stdin).getroot()
entry = root.find('a:entry', ns)
if entry is None: sys.exit('Paper not found')
title = entry.find('a:title', ns).text.strip().replace('\n', ' ')
authors = ' and '.join(a.find('a:name', ns).text for a in entry.findall('a:author', ns))
year = entry.find('a:published', ns).text[:4]
raw_id = entry.find('a:id', ns).text.strip().split('/abs/')[-1]
cat = entry.find('arxiv:primary_category', ns)
primary = cat.get('term') if cat is not None else 'cs.LG'
last_name = entry.find('a:author', ns).find('a:name', ns).text.split()[-1]
print(f'@article{{{last_name}{year}_{raw_id.replace(\".\", \"\")},')
print(f'  title     = {{{title}}},')
print(f'  author    = {{{authors}}},')
print(f'  year      = {{{year}}},')
print(f'  eprint    = {{{raw_id}}},')
print(f'  archivePrefix = {{arXiv}},')
print(f'  primaryClass  = {{{primary}}},')
print(f'  url       = {{https://arxiv.org/abs/{raw_id}}}')
print('}')
"
```
{% endraw %}

## Reading Paper Content

After finding a paper, read it:

```
# Abstract page (fast, metadata + abstract)
web_extract(urls=["https://arxiv.org/abs/2402.03300"])

# Full paper (PDF → markdown via Firecrawl)
web_extract(urls=["https://arxiv.org/pdf/2402.03300"])
```

For local PDF processing, see the `ocr-and-documents` skill.

### User-Provided URLs (e.g., markxiv.org)

The user sometimes provides paper URLs from `markxiv.org` instead of `arxiv.org`. This domain works similarly to arxiv.org or redirects to it. When the user provides a specific URL and says "仅读取链接所在页面的信息" (only read the information from the linked page), use browser tools to navigate to the exact URL and extract content:

```javascript
// Navigate to the exact URL provided
browser_navigate(url="https://markxiv.org/abs/2605.13719v1")

// Extract content from the page
browser_console(expression="document.body.innerText")
```

**Pitfall:** Do NOT redirect to arxiv.org when the user explicitly says to only read the linked page. Navigate to the exact URL they provided.

### Figure Extraction & Analysis

When the user asks about a specific figure (e.g., "图7是如何解读的"), use the workflow in `references/paper-figure-extraction.md`:
1. Navigate to the HTML version, enumerate all figures with `document.querySelectorAll`
2. Match by caption content (NOT by number — HTML numbering may differ from text)
3. Download the figure image with `curl`
4. If vision tools are unavailable, use PIL pixel sampling via `execute_code` as a fallback

**Pitfall — HTML figure numbering offset:** The arXiv HTML renderer sometimes numbers figures differently from the paper text. Tables rendered as `<figure>`, localization maps, or other elements can shift numbering by 1 or more. Always verify by caption content. (Example: Kimura+2025 text Figure 6 appeared as HTML Figure 7.)

### Domain Questions: Check Wiki First

For astrophysics domain questions (CVs, AGNs, SMBHs, reverberation mapping, etc.), check the local wiki at `/Users/li/AI/CV/wiki/` before searching externally. The wiki contains extracted paper content and is the primary source for domain knowledge.

### Full Paper Reading & Summarization Workflow

When the user asks "what does paper X say?", follow the multi-step workflow in `references/astronomy-paper-reading-workflow.md`: search wiki → arxiv → download PDF → extract text with pymupdf → summarize in Chinese → cross-reference with wiki.

## Common Categories

| Category | Field |
|----------|-------|
| `cs.AI` | Artificial Intelligence |
| `cs.CL` | Computation and Language (NLP) |
| `cs.CV` | Computer Vision |
| `cs.LG` | Machine Learning |
| `cs.CR` | Cryptography and Security |
| `stat.ML` | Machine Learning (Statistics) |
| `math.OC` | Optimization and Control |
| `physics.comp-ph` | Computational Physics |
| `astro-ph.SR` | Solar & Stellar Astrophysics (CVs, binaries, stellar accretion) |
| `astro-ph.HE` | High-Energy Astrophysical Phenomena (X-ray binaries, AGN, GRBs, compact objects) |
| `astro-ph.GA` | Astrophysics of Galaxies |
| `astro-ph.CO` | Cosmology and Nongalactic Astrophysics |

Full list: https://arxiv.org/category_taxonomy

### Domain cross-category search

Many astrophysics topics span multiple arXiv categories. When searching for a
topic like "accreting binaries" or "cataclysmic variables", check **both**
`astro-ph.SR` (stellar astrophysics — CVs, low-mass XB) and `astro-ph.HE`
(high-energy — X-ray binaries, compact objects). Papers commonly appear as
new submissions in one category and cross-lists in the other. The category
listing browser extraction (`references/category-listing-browser-extraction.md`)
is the most efficient approach: navigate to each category's `/new` page,
extract with `browser_console`, and deduplicate by arXiv ID (strip version
suffixes before comparing).

**Workflow:**
1. `browser_navigate` → `arxiv.org/list/<cat1>/new`, extract all entries
2. `browser_navigate` → `arxiv.org/list/<cat2>/new`, extract all entries
3. Deduplicate by arXiv ID (base ID without version suffix)
4. Sort by `published` date descending
5. Filter by topic relevance (title + abstract keywords)

## Helper Script

The `scripts/search_arxiv.py` script handles XML parsing and provides clean output:

```bash
python scripts/search_arxiv.py "GRPO reinforcement learning"
python scripts/search_arxiv.py "transformer attention" --max 10 --sort date
python scripts/search_arxiv.py --author "Yann LeCun" --max 5
python scripts/search_arxiv.py --category cs.AI --sort date
python scripts/search_arxiv.py --id 2402.03300
python scripts/search_arxiv.py --id 2402.03300,2401.12345
```

No dependencies — uses only Python stdlib.

---

## Semantic Scholar (Citations, Related Papers, Author Profiles)

arXiv doesn't provide citation data or recommendations. Use the **Semantic Scholar API** for that — free, no key needed for basic use (1 req/sec), returns JSON.

### Get paper details + citations

```bash
# By arXiv ID
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:2402.03300?fields=title,authors,citationCount,referenceCount,influentialCitationCount,year,abstract" | python3 -m json.tool

# By Semantic Scholar paper ID or DOI
curl -s "https://api.semanticscholar.org/graph/v1/paper/DOI:10.1234/example?fields=title,citationCount"
```

### Get citations OF a paper (who cited it)

```bash
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:2402.03300/citations?fields=title,authors,year,citationCount&limit=10" | python3 -m json.tool
```

### Get references FROM a paper (what it cites)

```bash
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:2402.03300/references?fields=title,authors,year,citationCount&limit=10" | python3 -m json.tool
```

### Search papers (alternative to arXiv search, returns JSON)

```bash
curl -s "https://api.semanticscholar.org/graph/v1/paper/search?query=GRPO+reinforcement+learning&limit=5&fields=title,authors,year,citationCount,externalIds" | python3 -m json.tool
```

### Get paper recommendations

```bash
curl -s -X POST "https://api.semanticscholar.org/recommendations/v1/papers/" \
  -H "Content-Type: application/json" \
  -d '{"positivePaperIds": ["arXiv:2402.03300"], "negativePaperIds": []}' | python3 -m json.tool
```

### Author profile

```bash
curl -s "https://api.semanticscholar.org/graph/v1/author/search?query=Yann+LeCun&fields=name,hIndex,citationCount,paperCount" | python3 -m json.tool
```

### Useful Semantic Scholar fields

`title`, `authors`, `year`, `abstract`, `citationCount`, `referenceCount`, `influentialCitationCount`, `isOpenAccess`, `openAccessPdf`, `fieldsOfStudy`, `publicationVenue`, `externalIds` (contains arXiv ID, DOI, etc.)

---

## SAO/NASA ADS (Astrophysics Data System)

For astronomy/astrophysics papers, especially older ones not on arXiv (pre-1992), use the **ADS API**. Requires a **free API token** (register at https://ui.adsabs.harvard.edu/help/api/). Returns JSON.

ADS is the standard database for astronomy literature — papers are identified by **bibcode** (e.g., `1995ApJ...438..610E`).

### Paper lookup by bibcode

All ADS API requests require an `Authorization: Bearer <token>` header.

```bash
# Set your ADS token
ADS_TOKEN="your-token-here"

curl -s -H "Authorization: Bearer $ADS_TOKEN" \
  "https://api.adsabs.harvard.edu/v1/search/query?q=bibcode%3A1995ApJ...438..610E&fl=title,abstract,bibcode&rows=1" \
  | python3 -m json.tool
```

### Search by author + year

```bash
curl -s -H "Authorization: Bearer $ADS_TOKEN" \
  "https://api.adsabs.harvard.edu/v1/search/query?q=author%3A%22Eracleous%22+year%3A1995&fl=title,bibcode,abstract&rows=5" \
  | python3 -m json.tool
```

### Search by title keywords

```bash
curl -s -H "Authorization: Bearer $ADS_TOKEN" \
  "https://api.adsabs.harvard.edu/v1/search/query?q=title%3A%22elliptical+disk%22+blr&fl=title,bibcode,citation_count&rows=10" \
  | python3 -m json.tool
```

### Get citations of a paper

```bash
curl -s -H "Authorization: Bearer $ADS_TOKEN" \
  "https://api.adsabs.harvard.edu/v1/search/query?q=citations(bibcode%3A1995ApJ...438..610E)&fl=title,bibcode,year,citation_count&rows=20" \
  | python3 -m json.tool
```

### Parse abstract from HTML page (fallback when API is slow)

```bash
curl -sL "https://ui.adsabs.harvard.edu/abs/1995ApJ...438..610E/abstract" 2>&1 | python3 -c "
import sys, re, html
text = sys.stdin.read()
m = re.search(r'<meta name=\"description\" content=\"([^\"]+)\"', text)
if m:
    print(html.unescape(m.group(1)))
"
```

### Useful ADS fields

`title`, `abstract`, `bibcode`, `author`, `year`, `citation_count`, `pub`, `doi`, `arxiv_class`, `keyword`

### Bibcode format

`YYYYJJJJJVVVVMPPPPA` where:
- `YYYY` = year
- `JJJJJ` = journal abbreviation (ApJ, MNRAS, A&A...)
- `VVVV` = volume
- `M` = section (`.` for main journal, `L` for letters)
- `PPPP` = page
- `A` = first author initial

Example: `1995ApJ...438..610E` → 1995, ApJ, volume 438, page 610, Eracleous.

## Complete Research Workflow

1. **"What's new" query**: `browser_navigate` to `arxiv.org/list/<category>/new` → extract with `references/category-listing-browser-extraction.md`
2. **Discover**: `python scripts/search_arxiv.py "your topic" --sort date --max 10`
3. **For astronomy**: Search ADS by keyword or bibcode (see ADS section above)
4. **Assess impact**: `curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:ID?fields=citationCount,influentialCitationCount"`
5. **Read abstract**: `web_extract(urls=["https://arxiv.org/abs/ID"])`
6. **Read full paper**: `web_extract(urls=["https://arxiv.org/pdf/ID"])`
7. **Find related work**: `curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:ID/references?fields=title,citationCount&limit=20"`
8. **Get recommendations**: POST to Semantic Scholar recommendations endpoint
9. **Track authors**: `curl -s "https://api.semanticscholar.org/graph/v1/author/search?query=NAME"`

## Browser-Based Fallbacks (use when API is down / rate-limited)

Two browser techniques, choose based on the question:

| User wants… | Use | Reference |
|---|---|---|
| Find papers about a topic | Search page (`/search/?query=…`) | `references/browser-search-fallback.md` |
| "What's new today in my field?" | Category listing (`/list/<cat>/new`) | `references/category-listing-browser-extraction.md` |

Both use `browser_navigate` + `browser_console` JS extraction. The category listing
is faster for "what's new" queries — one page gives every paper in a field without
constructing search queries that may miss results. **Pitfall:** the listing page
uses `<dl><dt><dd>` pairs with plain-text labels, NOT CSS classes. See the
reference for the correct JS extraction pattern.

## Rate Limits

| API | Rate | Auth |
|-----|------|------|
| arXiv | ~1 req / 3 seconds | None needed |
| Semantic Scholar | 1 req / second | None (100/sec with API key) |

**Pitfall — parallel queries:** The arXiv API ban-hammers parallel requests from the
same IP. When running 5+ queries in a script loop, insert `time.sleep(3)` — or better,
`time.sleep(5)` — between calls. Even `execute_code` with `urllib.request` in a loop
will hit `HTTP 429` if calls are made back-to-back without delays. The API appears to
use per-IP rate tracking; consecutive fast calls trigger a cool-down that can persist
for minutes. When 429s start, all subsequent calls also fail — switch to the browser
fallback immediately rather than retrying.

Note: arXiv API rate limits can be per-IP and aggressive — the API may return "Rate exceeded." text or empty XML without proper HTTP error codes. When this happens, use the browser-based search fallback above.

**Diagnosing 429 vs other failures:**
```bash
# Check HTTP status code directly
curl -w "%{http_code}" -s --max-time 15 "https://export.arxiv.org/api/query?search_query=all:YOUR+TOPIC&max_results=1" -o /dev/null
# 429 = rate limited, 200 = OK, 000 = timeout/network error

# Full verbose output to see response body
curl -v --max-time 15 "https://export.arxiv.org/api/query?search_query=all:YOUR+TOPIC&max_results=1" 2>&1 | tail -10
# 429 body is "Rate exceeded." (14 bytes)
```

**Recovery time:** after hitting 429, wait 3–5 minutes before retrying. The cooldown period is unpredictable (can persist for 10+ minutes in some cases).

## Daily Category Monitoring

When the user asks "what's new today" in a specific field (e.g., "today's papers on accreting binaries"):

**Best approach: browser-based listing pages.** The arXiv API is rate-limited and unreliable
for multi-query searches (returns 429 Too Many Requests). For daily monitoring, scrape the
category listing pages directly:

1. **Navigate** to the relevant category listing:
   - `https://arxiv.org/list/astro-ph.HE/new` (High Energy Astrophysical Phenomena)
   - `https://arxiv.org/list/astro-ph.SR/new` (Solar and Stellar Astrophysics)
   - `https://arxiv.org/list/astro-ph.GA/new` (Astrophysics of Galaxies)
   - Replace `astro-ph.HE` with any arXiv category code

2. **Extract papers** using `browser_console` JavaScript:
   ```javascript
   (() => {
       const out = [];
       document.querySelectorAll('dl dt').forEach((dt) => {
           const idLink = dt.querySelector('a[href*="/abs/"]');
           const id = idLink ? idLink.textContent.trim() : '';
           const dd = dt.nextElementSibling;
           if (!dd) return;
           const titleEl = dd.querySelector('.list-title');
           const title = titleEl ? titleEl.textContent.replace(/^Title:\s*/, '').trim() : '';
           const authorsEl = dd.querySelector('.list-authors');
           const authors = authorsEl ? authorsEl.textContent.replace(/^Authors:\s*/, '').replace(/\s+/g, ' ').trim() : '';
           const subjectsEl = dd.querySelector('.list-subjects');
           const subjects = subjectsEl ? subjectsEl.textContent.replace(/^Subjects:\s*/, '').trim() : '';
           out.push({id, title, authors: authors.substring(0, 200), subjects});
       });
       return JSON.stringify(out);
   })()
   ```

3. **Check cross-lists and replacements** — the listing page has three sections:
   - "New submissions" (truly new papers)
   - "Cross-lists" (papers from other categories cross-listed here)
   - "Replacements" (updates to previously submitted papers)

4. **Filter** for relevant topics using keyword matching on titles/abstracts

5. **Present** results grouped by relevance (direct, related, tangential)

**Pitfalls:**
- The API returns 429 errors quickly when making 5+ queries in rapid succession. Use 3-second
  delays between queries, or better, use the browser approach above.
- arXiv updates listings at 8pm US Eastern, Monday–Thursday. "Today's papers" on Friday
  will show Thursday's submissions.
- The `list-title` DOM class may vary across arXiv page versions — verify the selector works
  before relying on it for automated extraction.

## Notes

- arXiv returns Atom XML — use the helper script or parsing snippet for clean output
- Semantic Scholar returns JSON — pipe through `python3 -m json.tool` for readability
- arXiv IDs: old format (`hep-th/0601001`) vs new (`2402.03300`)
- PDF: `https://arxiv.org/pdf/{id}` — Abstract: `https://arxiv.org/abs/{id}`
- HTML (when available): `https://arxiv.org/html/{id}`
- For local PDF processing, see the `ocr-and-documents` skill

### arXiv HTML Page Fallback (when API is slow/down)

The `export.arxiv.org` API can time out. Fall back to scraping the abstract HTML page:

```bash
curl -sL --connect-timeout 8 --max-time 25 "https://arxiv.org/abs/2604.25163" 2>&1 | python3 -c "
import sys, re, html
text = sys.stdin.read()

# Title
t = re.search(r'<h1 class=\"title mathjax\">\s*<span class=\"descriptor\">Title:</span>\s*(.*?)\s*</h1>', text, re.DOTALL)
title = html.unescape(re.sub(r'<[^>]+>', ' ', t.group(1)).strip()) if t else ''

# Authors (from citation_author meta tags)
authors = []
for m in re.finditer(r'<meta name=\"citation_author\" content=\"([^\"]+)\"', text):
    authors.append(m.group(1))

# Abstract
a = re.search(r'<blockquote class=\"abstract mathjax\">\s*<span class=\"descriptor\">Abstract:</span>\s*(.*?)\s*</blockquote>', text, re.DOTALL)
abstract = html.unescape(re.sub(r'<[^>]+>', ' ', a.group(1)).strip()) if a else ''

# Subjects
s = re.search(r'<span class=\"primary-subject\">(.*?)</span>', text)
subjects = s.group(1).strip() if s else ''

# Submission date and comments
date_m = re.search(r'Submitted.*?([0-9]+ [A-Z][a-z]+ [0-9]{4})', text)
date = date_m.group(1) if date_m else ''
comment_m = re.search(r'<td class=\"tablecell comments mathjax\">(.*?)</td>', text, re.DOTALL)
comment = re.sub(r'<[^>]+>', '', comment_m.group(1)).strip() if comment_m else ''

print('TITLE:', title)
print('AUTHORS:', ', '.join(authors))
print('DATE:', date)
print('COMMENT:', comment)
print('SUBJECTS:', subjects)
print('ABSTRACT:', abstract[:500])
"
```

Note: `citation_author` meta tags are more reliable than parsing `<div class="authors">` which may contain affiliation text mixed with author names.

## ID Versioning

- `arxiv.org/abs/1706.03762` always resolves to the **latest** version
- `arxiv.org/abs/1706.03762v1` points to a **specific** immutable version
- When generating citations, preserve the version suffix you actually read to prevent citation drift (a later version may substantially change content)
- The API `<id>` field returns the versioned URL (e.g., `http://arxiv.org/abs/1706.03762v7`)

## Withdrawn Papers

Papers can be withdrawn after submission. When this happens:
- The `<summary>` field contains a withdrawal notice (look for "withdrawn" or "retracted")
- Metadata fields may be incomplete
- Always check the summary before treating a result as a valid paper
