# Paper Figure Extraction & Analysis from arXiv HTML

Techniques for locating, extracting, and analyzing figures from arXiv HTML papers when the user asks about specific figures or when vision tools are unavailable.

## Finding All Figures in a Paper

After navigating to `arxiv.org/html/ARXIV_ID`, enumerate all figures and captions:

```javascript
Array.from(document.querySelectorAll('figure, .ltx_figure, figcaption, .ltx_caption'))
  .map(el => ({
    tag: el.tagName,
    text: el.innerText?.substring(0, 200),
    imgSrc: el.querySelector('img')?.src
  }))
```

This returns a list with figure captions and image URLs, allowing you to identify which figure the user is asking about and download it for analysis.

## Finding a Specific Figure by Number

To locate a specific figure image URL:

```javascript
document.querySelector('img[src*="x7.png"]')?.src
```

Replace `x7.png` with the expected figure filename. arXiv HTML uses sequential naming: `x1.png`, `x2.png`, etc.

## Pitfall: HTML Figure Numbering ≠ Text/PDF Numbering

The arXiv HTML renderer may number figures differently from the paper's own text. Common causes:
- A localization/pointing map that appears before the first "text figure" is numbered Figure 1 in HTML
- Tables rendered as `<figure>` elements shift numbering
- Some papers use `Figure 1` for the first data figure in text but HTML assigns it as `Figure 2`

**Always verify by caption content, not by number.** When the user asks about "Figure 7" and you can't find it referenced in the body text, search for it by caption keywords or enumerate all figures. In the Kimura+2025 (2606.01158) case, the text's Figure 6 (Rubin/LSST constraints) appeared as Figure 7 in the HTML because a sky map was inserted as Figure 1.

## Downloading Figure Images

```bash
curl -sL -o /tmp/figure.png "https://arxiv.org/html/ARXIV_ID/xN.png"
```

## Analyzing Figure Content Without Vision Tools

When vision/image-analysis tools are unavailable, use PIL (Python Imaging Library) for pixel-level analysis:

```python
from PIL import Image
img = Image.open('/tmp/figure.png')
print(f"Size: {img.size}, Mode: {img.mode}")

# Sample pixel colors at strategic positions to detect layout
w, h = img.size
for y_pct in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]:
    y = int(h * y_pct)
    for x_pct in [0.02, 0.1, 0.3, 0.5, 0.7, 0.9, 0.98]:
        x = int(w * x_pct)
        px = img.getpixel((x, y))
        # px is an RGBA tuple; analyze colors to identify plot regions
```

This is a fallback — color sampling can reveal:
- Panel boundaries (white gaps between subplots)
- Colored regions (exclusion zones, confidence intervals)
- Text/axis labels (dark pixels at edges)
- Line colors (red, blue, yellow pixels along curves)

Run this via `execute_code` with PIL. Always combine pixel analysis with the figure caption and body text description — the text alone often provides enough detail for a substantive interpretation.
