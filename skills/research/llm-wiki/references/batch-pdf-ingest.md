# Batch PDF Extraction for Wiki Ingest

Full pymupdf extraction script with progress reporting, metadata collection, and SHA256 tracking.

## Script

```python
# batch_extract.py — extract text from all PDFs in a directory, save as wiki raw files
import pymupdf, os, hashlib, json

papers_dir = "/path/to/pdfs"   # source directory
raw_dir = "raw/papers"         # wiki raw/ destination
os.makedirs(raw_dir, exist_ok=True)

pdfs = sorted([f for f in os.listdir(papers_dir) if f.endswith('.pdf')])
print(f"Found {len(pdfs)} PDFs")

results = []
for i, pdf_name in enumerate(pdfs):
    path = os.path.join(papers_dir, pdf_name)
    try:
        doc = pymupdf.open(path)
        first_page = doc[0].get_text()[:2000] if len(doc) > 0 else ""
        full_text = ""
        for page in doc:
            full_text += page.get_text()
        doc.close()
        
        sha = hashlib.sha256(full_text.encode()).hexdigest()
        
        base = pdf_name.replace('.pdf', '')
        raw_path = os.path.join(raw_dir, f"{base}.md")
        raw_content = f"""---
source_url: file://{path}
ingested: YYYY-MM-DD  # replace with today
sha256: {sha}
---

{full_text}"""
        with open(raw_path, 'w') as f:
            f.write(raw_content)
        
        results.append({
            "pdf": pdf_name,
            "raw_path": raw_path,
            "sha": sha,
            "chars": len(full_text),
            "first_page_preview": first_page[:300]
        })
        
        if (i+1) % 10 == 0:
            print(f"  {i+1}/{len(pdfs)} done...")
            
    except Exception as e:
        print(f"  ERROR {pdf_name}: {e}")
        results.append({"pdf": pdf_name, "error": str(e)})

# Save metadata for categorization
with open("_batch_metadata.json", 'w') as f:
    json.dump(results, f, indent=2)

# Report problems
empty = [r for r in results if r.get("chars", 0) == 0]
if empty:
    print(f"\nWARNING: {len(empty)} files extracted 0 characters:")
    for e in empty:
        print(f"  - {e['pdf']}")

print(f"\nDone! {len(results)} files processed")
```

## Post-Extraction Categorization

After extraction, run this to preview all papers:

```python
import json
with open("_batch_metadata.json") as f:
    papers = json.load(f)

for i, p in enumerate(papers):
    preview = p.get("first_page_preview", "")[:200].replace('\n', ' ')
    chars = p.get("chars", 0)
    print(f"{i+1}. {p['pdf'][:60]:<65} {chars:>6}ch  | {preview}")
```

This lets you scan titles and authors to group papers by research theme.

## Common Issues

### Deduplication pitfalls

- **Prefix accumulation:** When replacing file references during dedup (e.g., renaming `Bruch+2019.md` → `vy-Bruch+2019.md`), do a SINGLE pass replacement. If the replacement is applied to content that was already updated, you get `vy-vy-Bruch+2019.md` → `vy-vy-vy-Bruch+2019.md`. **Root cause:** a simple `content.replace(old, new)` runs globally — if `old` is a substring of `new` (e.g., `Bruch+2019` is a substring of `vy-Bruch+2019`), a second pass on already-updated content adds another prefix. **Fix:** (1) replace old→new once, (2) immediately scan for `vy-vy-` or other accumulated prefix patterns, (3) fix any found. Better: use `re.sub` with word boundaries or verify the replacement didn't create a longer prefix.
- **Same SHA ≠ same paper:** Empty extractions (0 chars) all produce the SHA256 of empty string. Two files with the same empty SHA may be DIFFERENT papers that both failed extraction. Don't auto-delete based on empty SHA alone.
- **Update ALL references:** When deleting a duplicate, scan ALL wiki pages (frontmatter `sources:`, body `[[wikilinks]]`, provenance `^[raw/papers/...]`) for references to the deleted file. Use `search_files` across the entire wiki.

### 0-character extraction
- Image-only PDFs (scanned without OCR layer) → use `marker-pdf` instead
- Corrupted or DRM-protected PDFs → flag as uningestable, note in log
- Some theses or old IBVS circulars may be formatted as bitmap scans

### Non-domain files
- Check first-page preview for off-topic content
- Do NOT ingest non-domain files (e.g., chemistry papers in an astronomy directory)
- Note in log entry which files were skipped and why

### Duplicate files
- Some PDF directories contain duplicate copies (e.g., `paper.pdf` and `paper copy 2.pdf`)
- SHA256 dedup: after extraction, scan for identical SHAs
- Both copies are saved (raw/ is immutable) but flag in the log

### Cleanup
- Remove the `_batch_metadata.json` temp file after categorization is complete

### Downloading arxiv PDFs

`curl` and `wget` frequently timeout when downloading from `arxiv.org/pdf/`. Python's `urllib.request` with a proper User-Agent header is more reliable:

```python
import urllib.request, ssl
ctx = ssl.create_default_context()
req = urllib.request.Request('https://arxiv.org/pdf/XXXX.XXXXX', headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req, timeout=60, context=ctx) as r:
    with open('output.pdf', 'wb') as f:
        f.write(r.read())
```

Download one paper at a time (batch requests compound timeout risk). The system Python at `/usr/bin/python3` may lack `fitz`/`pymupdf` — use `/Users/li/miniconda3/envs/main/bin/python3` for PDF text extraction.
