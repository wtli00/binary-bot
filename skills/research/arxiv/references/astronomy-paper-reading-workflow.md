# Astronomy Paper Reading & Summarization Workflow

Complete workflow for reading and summarizing astronomy/astrophysics papers, especially when the user asks "what does paper X say?" in Chinese.

## Workflow

### 1. Check local wiki first

The user maintains a wiki at `/Users/li/AI/CV/wiki/` with extracted paper content. Search before going online:

```bash
# Search for author/year/topic references in wiki
search_files(path="/Users/li/AI/CV/wiki", pattern="Author+Year|keyword", target="content")
search_files(path="/Users/li/AI/CV/wiki/raw/papers", pattern="*Author*", target="files")
```

If the paper is already in the wiki, read and summarize from the local `.md` file.

### 2. Search arXiv

Use the arXiv search page (browser or API) to find the paper. For astronomy papers, `astro-ph.SR` and `astro-ph.HE` are the most common categories for CVs/compact binaries.

```bash
# Browser approach (avoids API rate limits)
browser_navigate(url="https://arxiv.org/search/?query=Author+keyword&searchtype=all")
```

Get the arXiv ID (e.g., `0906.2713`).

### 3. Download PDF

```bash
curl -sL "https://arxiv.org/pdf/0906.2713.pdf" -o /tmp/paper.pdf
```

### 4. Extract text with PyMuPDF

```python
import fitz  # pymupdf — both 'import fitz' and 'import pymupdf' work
doc = fitz.open('/tmp/paper.pdf')
text = ''
for page in doc:
    text += page.get_text()
# Read in chunks of 15000 chars for long papers
print(text[:15000])
print(text[15000:30000])
# etc.
```

### 5. Summarize in Chinese

The user communicates in Chinese. Provide a structured summary including:
- **论文基本信息** (authors, journal, year, arXiv ID)
- **核心问题** — what question does the paper address?
- **方法** — simulation setup, observational approach, etc.
- **主要结果** — key findings, equations, quantitative results
- **局限性** — what the paper doesn't address or acknowledge
- **与其他工作的关系** — how it connects to papers already in the wiki

### 6. Cross-reference with wiki

Check if the paper is cited by other papers already in the wiki. Use `search_files` to find references to the author+year combination across all wiki content. This helps contextualize the paper within the user's existing knowledge base.

## Pitfalls

- **ADS CAPTCHA**: `ui.adsabs.harvard.edu` has aggressive bot detection. Prefer arxiv search or the arxiv API over ADS for initial paper lookup. Use ADS only when the paper is not on arxiv (pre-1992 papers).
- **`web_extract` not always available**: In some environments, the `web_extract` tool is not present. Fall back to `curl` + `fitz` for PDF processing.
- **Large papers**: Astronomy papers can be 15+ pages. Extract text in chunks (`text[:15000]`, `text[15000:30000]`, etc.) rather than trying to print the entire text at once.
- **Import name**: `pip install pymupdf` but `import fitz` — both work. Don't waste time on this.
