# Paper Ingestion → Wiki Update Workflow

This documents the end-to-end workflow used for ingesting foundational theoretical papers into the CV wiki, as demonstrated with Hirose+Osaki (1990) and Lubow (1992).

## Step 1: Extract + Save Raw

```bash
# OCR scanned PDFs (marker-pdf via clean venv)
/tmp/marker_venv/bin/marker_single "$PDF" --output_dir /path/to/marker_output/ --output_format markdown

# Compute SHA256 and save raw .md
python3 -c "
import hashlib
with open('markdown_output.md') as f:
    body = f.read()
sha = hashlib.sha256(body.encode()).hexdigest()
"

# Write to wiki/raw/papers/ with frontmatter:
# ---
# source_url: file:///Users/li/VY_Scl/Papers/PaperName.pdf
# ingested: YYYY-MM-DD
# sha256: <hex>
# ---
```

## Step 2: Manage PDF

```bash
# Copy to Papers directory
cp "$PDF" /Users/li/VY_Scl/Papers/PaperName.pdf

# Symlink to wiki raw/papers/pdf/
ln -sf /Users/li/VY_Scl/Papers/PaperName.pdf /Users/li/AI/CV/wiki/raw/papers/pdf/PaperName.pdf
```

## Step 3: Update Wiki Pages

For a foundational theory paper (e.g., Hirose+Osaki 3:1 resonance, Lubow 1992 precession):

1. **Add to `cv-superhumps.md` frontmatter `sources:`** — always
2. **Add a new subsection** in the relevant concept page with:
   - Paper citation (Author+Year, Journal, Volume, Page)
   - Key equations (verbatim from paper)
   - Physical interpretation in Chinese where appropriate
   - Provenance marker `^[raw/papers/file.md]`
3. **Add to `3to1-resonance-physical-mechanism.md`** a new Q section if the paper contributes a distinct physical insight (not just confirmation):
   - Include original English quotes in blockquotes
   - Chinese commentary on physical meaning
   - Cross-reference to related papers already in the wiki
4. **Update cross-paper comparison tables** — add the paper to comparison tables in all relevant concept/query pages
5. **Update paper writing suggestions** if the paper provides citable quotes
6. **Update See Also sections** — add wikilinks to the raw paper

## Step 4: Cross-Reference Between Papers

When multiple papers cover the same topic (e.g., 3:1 resonance):
- Note where one paper **critiques** another (e.g., Lubow 1992 explicitly critiques Hirose+Osaki 1990's precession rate)
- Build an ASCII diagram showing the intellectual lineage
- Distinguish: numerical discovery → analytic proof → nonlinear dynamics → observational confrontation

## Step 5: Update Navigation

```
# Bump 'updated' date in all modified pages
# Add to log.md:
## [YYYY-MM-DD] ingest | Paper Title (Journal Volume, Page)
- Created: raw/papers/file.md
- Updated: concepts/page1.md (what was added)
- Updated: queries/page2.md (what was added)
- Updated: index.md
```

## Key Paper Sequences in This Wiki

```
Whitehurst (1988)  → ND: First SPH demonstration of 3:1 tidal instability
Hirose & Osaki (1990) → AP: Mathieu equation parametric resonance proof
Lubow (1991) → MC: Mode-coupling chain (tidal→wave→eccentricity→stress)
Lubow (1992) → ND+Critique: φ₂ suppression, precession 3-components, critiques H&O
Pearson (2006) → OC: Confronts theory with observation, ε-q relation, notes 4:3 fits better
```

ND = Numerical Discovery, AP = Analytic Proof, MC = Mode Coupling, OC = Observational Confrontation
