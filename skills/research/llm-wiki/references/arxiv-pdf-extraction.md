# Arxiv PDF Download & Text Extraction

> Reusable patterns for downloading arxiv papers and extracting text for wiki ingestion.

## Downloading PDFs

### Problem: curl/wget timeout on arxiv
Arxiv PDF downloads frequently timeout with `curl` or `wget`. Use Python `urllib` with a User-Agent header instead.

```python
import urllib.request, ssl
ctx = ssl.create_default_context()
url = "https://arxiv.org/pdf/XXXX.XXXXX"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=60, context=ctx) as r:
    with open("paper.pdf", "wb") as f:
        f.write(r.read())
```

This works reliably when curl/wget fail. The key is the `User-Agent` header.

### Arxiv ID patterns
- Modern: `https://arxiv.org/pdf/XXXX.XXXXX` (e.g., 0704.1519, 0806.3873, 0906.2713)
- Legacy (pre-2007): `https://arxiv.org/pdf/astro-ph/YYMMDDNN` (e.g., astro-ph/9808005)
- **Pitfall:** Legacy IDs may collide with wrong papers. Always verify the downloaded PDF's title page matches the expected paper.

### Pre-arxiv papers (1980s–1990s)
Many foundational CV papers predate arxiv. Access strategies:
1. **ADS article service**: `https://articles.adsabs.harvard.edu/pdf/<BIBCODE>`
2. **Publisher DOI**: direct DOI links may have Cloudflare/CAPTCHA
3. **Author personal pages**: some authors host PDFs

**Never guess bibcodes.** A wrong bibcode downloads a completely different paper.

## Extracting Text from PDFs

### PyMuPDF (fitz)
Available in conda main env: `/Users/li/miniconda3/envs/main/bin/python3`

```python
import fitz, hashlib

pdf_path = "paper.pdf"
sha = hashlib.sha256(open(pdf_path, "rb").read()).hexdigest()
doc = fitz.open(pdf_path)
text = ""
for page in doc:
    text += page.get_text()
```

### Extracting abstract/metadata
```python
lines = text.split("\n")
# Find abstract boundary
for i, line in enumerate(lines):
    if "Abstract" in line or "ABSTRACT" in line:
        abs_start = i
    if abs_start and i > abs_start and ("Key words" in line or "Key Words" in line or "INTRODUCTION" in line):
        abs_end = i
        break
abstract = " ".join(lines[abs_start+1:abs_end]).strip()
```

### Finding specific content
```python
# Search for keywords in extracted text
keywords = ["timescale", "time-scale", "e-folding", "growth rate"]
for i, line in enumerate(lines):
    if any(kw in line.lower() for kw in keywords):
        context = lines[max(0,i-3):i+6]
        print(f"--- Line {i} ---")
        print("\n".join(context))
```

## Searching Arxiv

### Browser-based search
```
https://arxiv.org/search/?query=AUTHOR+KEYWORDS&searchtype=all
```

### Finding specific papers
```
https://arxiv.org/abs/XXXX.XXXXX    # abstract page
https://arxiv.org/pdf/XXXX.XXXXX    # direct PDF
https://arxiv.org/html/XXXX.XXXXX   # HTML (only for recent papers)
```

**Pitfall:** HTML versions only exist for papers submitted after ~2023. Older papers only have PDF.

## Wiki Entry Creation Pattern

After downloading and extracting:

1. Copy PDF to `raw/papers/pdf/Author+Year+short_title.pdf`
2. Compute SHA256 of the PDF file
3. Create `raw/papers/vy-Author+Year+short_title.md` with:
   ```yaml
   ---
   source_url: file:///path/to/raw/papers/pdf/Author+Year+short_title.pdf
   ingested: YYYY-MM-DD
   sha256: <hex>
   ---
   [📄 PDF: Author+Year+short_title.pdf](pdf/Author+Year+short_title.pdf)

   <Journal, Volume, Pages (Year)>
   doi:<DOI>
   <Title>
   <Authors>
   <Affiliations>

   ABSTRACT
   <Full abstract text>
   ```
4. Update index.md and log.md

### User-Provided PDFs (Not Downloaded from Arxiv)

When the user places PDFs directly in the wiki directory (e.g., for pre-arxiv papers not available online):

1. **Verify the PDF** — extract first page text to confirm it matches the expected paper
2. **Extract all metadata from the PDF itself** — title, authors, abstract, journal, DOI from the first page text. Do NOT rely on filename for metadata.
3. **Compute SHA256** of the PDF file (not extracted text)
4. **Note filename conventions** — user-provided filenames may use different capitalization (e.g., `lubow+1991+eccentricDI.pdf` with lowercase 'l'). Keep the user's filename as-is; the md file uses the same base name.
5. **Create the md entry** following the same frontmatter pattern above
