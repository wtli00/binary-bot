# Figure Band Identification

When a paper's figure caption says "SDSS images" without specifying the band (g/r/i/composite), use this diagnostic workflow:

## Steps

1. **Search the paper text** for mentions of SDSS filters, bands, or color composites (gri, g-band, r-band, i-band, composite, color image). Check the figure caption, data section, and methods section.

2. **Search the predecessor paper** (if this is a follow-up study) for the same convention.

3. **Extract the figure from PDF**:
   ```bash
   python3 -c "
   import fitz
   doc = fitz.open('paper.pdf')
   # Find figure page (check fig caption position earlier)
   page = doc[page_index]
   img = page.get_images(full=True)[0]
   base = doc.extract_image(img[0])
   with open('figure.png', 'wb') as f:
       f.write(base['image'])
   "
   ```

4. **Analyze RGB channel statistics**:
   ```bash
   python3 -c "
   from PIL import Image
   img = Image.open('figure.png')
   print(f'Mode: {img.mode}')
   if img.mode in ('RGB', 'RGBA'):
       r, g, b = img.split()
       r_mean = sum(r.getdata()) / (img.width * img.height)
       g_mean = sum(g.getdata()) / (img.width * img.height)
       b_mean = sum(b.getdata()) / (img.width * img.height)
       print(f'Mean R={r_mean:.1f}, G={g_mean:.1f}, B={b_mean:.1f}')
       # If channels differ by < 2%, effectively grayscale → likely single-band (r-band default)
       # If channels differ notably → likely gri 3-color composite
   "
   ```

5. **Apply domain knowledge**:
   - **Channels nearly identical** → single-band monochrome. Default is SDSS r-band (best seeing, best S/N).
   - **Channels differ significantly** → gri 3-color composite.
   - **"SDSS images" without qualification** in ApJ/Galaxies papers most commonly means either:
     - SDSS r-band (for morphological display)
     - SDSS gri composite from SkyServer (for general visualization)

6. **State the conclusion honestly**: if the paper doesn't specify, say so explicitly rather than assuming. Note the most likely band based on channel analysis + convention, but flag the uncertainty.

## Example

Eberhard & Reines (2026), Figure 1: "SDSS images of the 16 galaxies..." — no band specified. Extracted image shows RGB channels: R=170.3, G=171.2, B=168.4 (differences < 1.5%). Effectively grayscale. Likely SDSS r-band single-channel image.
