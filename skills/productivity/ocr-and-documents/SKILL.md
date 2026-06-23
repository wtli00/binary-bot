---
name: ocr-and-documents
description: "Extract text from PDFs/scans (pymupdf, marker-pdf)."
version: 2.4.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [PDF, Documents, Research, Arxiv, Text-Extraction, OCR]
    related_skills: [powerpoint]
---

# PDF & Document Extraction

For DOCX: use `python-docx` (parses actual document structure, far better than OCR).
For PPTX: see the `powerpoint` skill (uses `python-pptx` with full slide/notes support).
This skill covers **PDFs and scanned documents**.

## Step 1: Remote URL Available?

If the document has a URL, **always try `web_extract` first**:

```
web_extract(urls=["https://arxiv.org/pdf/2402.03300"])
web_extract(urls=["https://example.com/report.pdf"])
```

This handles PDF-to-markdown conversion via Firecrawl with no local dependencies.

Only use local extraction when: the file is local, web_extract fails, or you need batch processing.

## Step 2: Choose Local Extractor

| Feature | pymupdf (~25MB) | marker-pdf (~3-5GB) |
|---------|-----------------|---------------------|
| **Text-based PDF** | ✅ | ✅ |
| **Scanned PDF (OCR)** | ❌ | ✅ (90+ languages) |
| **Tables** | ✅ (basic) | ✅ (high accuracy) |
| **Equations / LaTeX** | ❌ | ✅ |
| **Code blocks** | ❌ | ✅ |
| **Forms** | ❌ | ✅ |
| **Headers/footers removal** | ❌ | ✅ |
| **Reading order detection** | ❌ | ✅ |
| **Images extraction** | ✅ (embedded) | ✅ (with context) |
| **Images → text (OCR)** | ❌ | ✅ |
| **EPUB** | ✅ | ✅ |
| **Markdown output** | ✅ (via pymupdf4llm) | ✅ (native, higher quality) |
| **Install size** | ~25MB | ~3-5GB (PyTorch + models) |
| **Speed** | Instant | ~1-14s/page (CPU), ~0.2s/page (GPU) |

**Decision**: Use pymupdf unless you need OCR, equations, forms, or complex layout analysis.

**How to detect a scanned PDF**: Run pymupdf `get_text()` first. If every page returns only a single bibcode/watermark line (e.g., `"1990PASJ...42..135H"`) with no body text, the PDF is a scanned image — switch to marker-pdf. If pages have structured text (paragraphs, headings), use pymupdf.

If the user needs marker capabilities but the system lacks ~5GB free disk:
> "This document needs OCR/advanced extraction (marker-pdf), which requires ~5GB for PyTorch and models. Your system has [X]GB free. Options: free up space, provide a URL so I can use web_extract, or I can try pymupdf which works for text-based PDFs but not scanned documents or equations."

---

## pymupdf (lightweight)

```bash
pip install pymupdf pymupdf4llm
```

**Via helper script**:
```bash
python scripts/extract_pymupdf.py document.pdf              # Plain text
python scripts/extract_pymupdf.py document.pdf --markdown    # Markdown
python scripts/extract_pymupdf.py document.pdf --tables      # Tables
python scripts/extract_pymupdf.py document.pdf --images out/ # Extract images
python scripts/extract_pymupdf.py document.pdf --metadata    # Title, author, pages
python scripts/extract_pymupdf.py document.pdf --pages 0-4   # Specific pages
```

**Inline**:
```bash
python3 -c "
import fitz  # pymupdf — both 'import fitz' and 'import pymupdf' work
doc = fitz.open('document.pdf')
for page in doc:
    print(page.get_text())
"
```

**Pitfall — import name:** The package is `pymupdf` (installed via `pip install pymupdf`) but the classic import name is `fitz`. Both `import fitz` and `import pymupdf` work and refer to the same module. Use whichever you prefer; `fitz` is shorter and matches older tutorials.

---

## marker-pdf (high-quality OCR)

```bash
# Check disk space first
python scripts/extract_marker.py --check

pip install marker-pdf
```

### Method 1: CLI (preferred — avoids Python env issues)

Always prefer the `marker_single` CLI over the helper script. The CLI is a standalone binary installed with `marker-pdf` and avoids the risk of the helper script running under the wrong Python.

```bash
# Find the CLI
which marker_single

# Run it with the full path
/Users/li/miniconda3/envs/main/bin/marker_single doc.pdf --output_dir ./out/ --output_format markdown

# Batch
marker /path/to/folder --workers 4
```

### Method 2: Helper script (fallback)

```bash
python scripts/extract_marker.py document.pdf                # Markdown
python scripts/extract_marker.py document.pdf --json         # JSON with metadata
python scripts/extract_marker.py document.pdf --output_dir out/  # Save images
python scripts/extract_marker.py document.pdf --use_llm      # LLM-boosted accuracy
```

### Pitfall A: `ModuleNotFoundError: No module named 'marker'`

The helper script uses the default `python3`, which may not have marker-pdf installed. Use `which marker_single` and the CLI path directly instead.

### Pitfall B: Conda numpy/TensorFlow conflict

Conda environments often accumulate conflicting deps: `numpy ≥2.0` breaks `tensorflow` (requires `numpy<2.0`). Running `marker_single` under such an env crashes with:
```
ImportError: numpy.core.umath failed to import
```
because TF's import chain hits `ml_dtypes` before marker-pdf can load.

**Root cause**: conda's resolver lets numpy 2.x coexist with TF 2.x, but they're incompatible at import time.

**Fix — isolate in a clean venv** (do NOT downgrade numpy in the conda env; it cascades into AstroPy/gpflow/numba breakage):

```bash
# (1) Find a clean non-conda Python
/usr/bin/python3 --version          # macOS system (3.9.x)
/opt/homebrew/bin/python3 --version  # Homebrew (3.14.x)

# (2) Create venv + install marker-pdf (~2 min)
/opt/homebrew/bin/python3 -m venv /tmp/marker_venv
/tmp/marker_venv/bin/pip install marker-pdf

# (3) Run OCR
/tmp/marker_venv/bin/marker_single doc.pdf --output_dir ./out/ --output_format markdown

# (4) Clean up (venv is ~5GB with PyTorch + models)
rm -rf /tmp/marker_venv
```

This isolates marker-pdf from the conda chain entirely. The venv under Homebrew Python gets its own clean PyTorch/transformers stack with no TF dependency.

---

## Arxiv Papers

```
# Abstract only (fast)
web_extract(urls=["https://arxiv.org/abs/2402.03300"])

# Full paper
web_extract(urls=["https://arxiv.org/pdf/2402.03300"])

# Search
web_search(query="arxiv GRPO reinforcement learning 2026")
```

## Split, Merge & Search

pymupdf handles these natively — use `execute_code` or inline Python:

```python
# Split: extract pages 1-5 to a new PDF
import pymupdf
doc = pymupdf.open("report.pdf")
new = pymupdf.open()
for i in range(5):
    new.insert_pdf(doc, from_page=i, to_page=i)
new.save("pages_1-5.pdf")
```

```python
# Merge multiple PDFs
import pymupdf
result = pymupdf.open()
for path in ["a.pdf", "b.pdf", "c.pdf"]:
    result.insert_pdf(pymupdf.open(path))
result.save("merged.pdf")
```

```python
# Search for text across all pages
import pymupdf
doc = pymupdf.open("report.pdf")
for i, page in enumerate(doc):
    results = page.search_for("revenue")
    if results:
        print(f"Page {i+1}: {len(results)} match(es)")
        print(page.get_text("text"))
```

No extra dependencies needed — pymupdf covers split, merge, search, and text extraction in one package.

---

## Notes

## Notes

- `web_extract` is always first choice for URLs
- pymupdf is the safe default — instant, no models, works everywhere
- marker-pdf is for OCR, scanned docs, equations, complex layouts — install only when needed
- Both helper scripts accept `--help` for full usage
- marker-pdf downloads ~2.5GB of models to `~/.cache/huggingface/` on first use
- For Word docs: `pip install python-docx` (better than OCR — parses actual structure)
- For PowerPoint: see the `powerpoint` skill (uses python-pptx)

### Pitfall — Conda env numpy/TensorFlow conflict

The conda `main` environment often has numpy ≥2.0 which conflicts with TensorFlow ≤2.16 (requires numpy<2.0). When importing `marker`, TensorFlow's numpy check crashes. **Do NOT try to fix numpy in conda** — use a clean isolated venv instead:

```bash
# Use homebrew Python (Python 3.14, avoids conda entirely)
/opt/homebrew/bin/python3 -m venv /tmp/marker_venv
/tmp/marker_venv/bin/pip install marker-pdf
# Then run OCR with:
/tmp/marker_venv/bin/marker_single "$PDF" --output_dir /path/to/output/ --output_format markdown
```

The helper script `scripts/extract_marker.py` may also use the conda Python and hit the same conflict. Always verify which Python `marker_single` resolves to before running, and prefer the clean venv path when available.

Note: This workaround was saved to memory as well, but the canonical fix lives here.
