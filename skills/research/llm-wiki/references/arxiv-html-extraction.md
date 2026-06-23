# Arxiv HTML Page Extraction Workflow

When the user asks about a specific paper from arxiv (or markxiv.org), and you need to extract specific information (e.g., "how many nova-like variables in their sample?", "do they report superhumps?"):

## Workflow

1. **Navigate to arxiv HTML**: Use `browser_navigate` to `https://arxiv.org/html/<ID>v<version>` (experimental HTML, not PDF)
2. **Use `browser_console` with JavaScript** to search for specific terms:
   ```javascript
   const txt = document.body.innerText;
   const lns = txt.split('\n');
   const rel = [];
   for (let i = 0; i < lns.length; i++) {
     const ln = lns[i].toLowerCase();
     if (ln.includes('<search_term>')) {
       rel.push({line: i, text: lns[i].substring(0, 300)});
     }
   }
   JSON.stringify(rel.slice(0, 20));
   ```
3. **Iterate searches** with different keywords to build a complete picture
4. **Read specific line ranges** using `browser_console` to get surrounding context:
   ```javascript
   const lns2 = document.body.innerText.split('\n');
   JSON.stringify(lns2.slice(startLine, endLine).map((t,i) => ({line: startLine+i, text: t})));
   ```

## Downloading arxiv PDFs

arxiv PDF downloads via `curl` or `terminal` frequently timeout (>60s) due to rate limiting or CDN issues. **Python urllib with a custom User-Agent is more reliable:**

```python
import urllib.request, ssl
ctx = ssl.create_default_context()
req = urllib.request.Request('https://arxiv.org/pdf/<ID>', headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req, timeout=60, context=ctx) as r:
    with open('output.pdf', 'wb') as f:
        f.write(r.read())
```

For batch downloads, add a sleep between requests to avoid rate limiting.

**Pre-arxiv papers** (before ~1992): not available on arxiv at all. Access via ADS article service (`https://articles.adsabs.harvard.edu/pdf/<BIBCODE>`), publisher DOI, or author pages. **NEVER guess bibcodes** — verify against the paper's own reference list or ADS record first.

## PDF Text Extraction for Keyword Search

When you need to search for specific content across multiple downloaded PDFs (e.g., "which papers discuss eccentricity timescales?"):

```bash
/Users/li/miniconda3/envs/main/bin/python3 -c "
import fitz
doc = fitz.open('paper.pdf')
text = ''.join(page.get_text() for page in doc)
lines = text.split('\n')
for i, line in enumerate(lines):
    if 'keyword' in line.lower():
        context = lines[max(0,i-3):i+6]
        print(f'--- Line {i} ---')
        print('\n'.join(context))
"
```

Use the **conda Python** (`/Users/li/miniconda3/envs/main/bin/python3`) — the default system Python may lack `fitz` (pymupdf).

## Pitfalls

- **Variable redeclaration**: `browser_console` persists variables across calls. Use different variable names each time (e.g., `txt2`, `txt3` etc.) or use `const` inside an IIFE.
- **markxiv.org may fail**: If markxiv.org returns an empty page or error, fall back to `https://arxiv.org/abs/<ID>` for abstract, then `https://arxiv.org/html/<ID>v3` for full text.
- **Version number**: HTML version may lag behind. Try v1, v2, v3 if one doesn't work.
- **Large papers**: For papers with 1000+ lines, targeted keyword searches are more efficient than reading full sections.
- **Wrong arxiv ID for old papers**: When searching for a pre-2000 paper on arxiv, the ID format may be `astro-ph/YYMMNNN` (old style) not `YYMM.NNNNN` (new style). The old format URLs redirect or 404. Try the arxiv search interface instead of guessing IDs.
