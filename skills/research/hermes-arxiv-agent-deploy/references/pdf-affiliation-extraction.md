# PDF Affiliation Extraction Patterns for arXiv Papers

## The Core Problem

arXiv PDFs (generated from LaTeX) concatenate footnote numbers directly to institution names with **no space**:

```
1CanadianInstituteforTheoreticalAstrophysics,UniversityofToronto,60St.GeorgeStreet,Toronto,ONM5S3H8,Canada
2MaxPlanckInstituteforRadioastronomy,aufdemHügel69,Bonn,Germany
```

A regex like `^\d+\s+[A-Z]` will **miss these entirely**. The correct pattern is `^\d+[A-Z]` (number immediately followed by uppercase letter).

## Extraction Strategy

### Step 1: Detect paper format and locate affiliation block

**First**, check the first page header (before "ABSTRACT"). If it contains numbered institution lines (`^1 University...`), extract from there. If it has author superscripts but NO matching institution lines and contains the phrase "Affiliations can be found after the references", this is an **A&A-format paper** — skip the header and scan the last 3–5 pages instead (see Pitfall 5).

For non-A&A papers, cut at "ABSTRACT":

```python
abstract_idx = text.find('ABSTRACT')
if abstract_idx > 0:
    header = text[:abstract_idx]
```

### Step 2: Match glued-number affiliations

```python
import re

# Number glued to text: "1University..."
m = re.match(r'^(\d+)([A-Z].+)', line.strip())
# Number with space: "1 University..."
m = re.match(r'^(\d+)\s+([A-Z].+)', line.strip())
```

### Step 3: Validate with institution keywords

Only accept lines containing known institution markers:

```python
INST_KWS = [
    'University', 'Institute', 'Observatory', 'Laboratory', 'Center', 'Centre',
    'Department', 'School', 'College', 'Academy', 'Max Planck', 'NASA', 'ESA',
    'CERN', 'NOIRLab', 'NRAO', 'ESO', 'Technion', 'Weizmann', 'INFN', 'CNRS',
    'MPA', 'MPE', 'Astronomy', 'Astrophysics', 'Physics', 'Sapienza', 'Sabancı',
    'ISRO', 'IUCAA', 'TIFR', 'Jet Propulsion', 'Lawrence', 'Fermilab',
    'Flatiron', 'Raman Research', 'Inter-University',
    # Add more as needed for your domain
]

def has_inst_keyword(text):
    return any(kw.lower() in text.lower() for kw in INST_KWS)
```

### Step 4: Clean CamelCase artifacts

LaTeX PDF rendering often removes spaces in compound names:

```
DepartmentofPhysics → Department of Physics
SchoolofAstronomyandSpaceScience → School of Astronomy and Space Science
```

Fix with regex:

```python
text = re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', text)
```

### Step 5: Remove noise

- Filter words with 20+ consecutive letters (garbled PDF extraction)
- Remove URLs and email addresses
- Remove trailing footnote markers

## Common PDF Layouts

| Layout | Pattern | Example |
|--------|---------|---------|
| A&A (ESO) | Numbered footnotes AFTER references (not header) | `1 LIRA, Observatoire de Paris...` on last pages |
| MNRAS | `1InstitutionName` in header block | `1SabancıUniversity,...` |
| APS/PRD | `1 Institution Name` (with space) in header | `1 Max Planck Institute...` |
| Springer | Footnote superscripts + indented block | `*Institution; †Institution` |

**A&A (ESO) critical note**: A&A manuscripts declare affiliations on page 1 as numbered superscripts on author names, but the actual numbered institution list appears AFTER the references section, typically on one of the last few pages. Page 1 only says "(Affiliations can be found after the references)". Do NOT limit extraction to the first 2 pages — scan the entire PDF, and if the header has author superscripts but no matching numbered institution lines, search the last 3 pages for the `^1 <Institution>` pattern.

## Pitfalls

### 1. CamelCase split over-generates

`GRS1915+105` → `GRS 1915+105` (fine), but `ISITECampus` → `ISITE Campus` (acceptable) while `St.GeorgeStreet` → `St. George Street` (good). The regex `(?<=[a-z])(?=[A-Z])` is safe for most cases but may split abbreviations like `NASA` → `NAS A`. Post-clean by checking if single-letter tokens exist.

### 2. Some PDFs have no numbered affiliations

MNRAS papers sometimes use a single block paragraph without numbers. In that case, fall back to scanning all header lines for institution keywords.

### 3. Duplicate affiliations across authors

Multiple authors may share the same affiliation (same number). Deduplicate when building the final string.

### 4. `execute_code` sandbox lacks project packages

The `execute_code` sandbox uses a different Python environment. Always use `terminal` for scripts requiring `pdfplumber`, `openpyxl`, etc.

```bash
# Verify before running:
python3 -c "import pdfplumber; print('OK')"
```

### 5. A&A manuscripts hide affiliations after references

## Recommended Workflow for Cron Jobs

### Step 0: Extract PDF text (pdftotext preferred)

**Always prefer `pdftotext` first.** It's a POSIX command-line tool from poppler that requires no Python dependencies and is simpler than any Python PDF library:

```bash
# Extract first 2 pages (sufficient for most non-A&A papers)
pdftotext -f 1 -l 2 "$pdf_path" -
# For A&A papers: extract last 3 pages to catch post-references affiliations
total_pages=$(pdftotext "$pdf_path" - 2>&1 | wc -l | awk '{print int($1/60)+1}')  # rough estimate
pdftotext -f $((total_pages-2)) -l $total_pages "$pdf_path" -
```

Only fall back to Python libraries when `pdftotext` is unavailable:
```bash
# Check availability
which pdftotext && echo "OK" || echo "Install: brew install poppler"
```

### Step 1: Isolate the target block FIRST, then extract

**CRITICAL: never run affiliation regex against the full PDF text.** Body text frequently contains institution-name fragments (e.g., "ESO programmes", "European Southern Observatory under ESO programmes", "Mpc from Earth (Tully et al") that will be falsely matched. The institution keyword filter alone is insufficient — it will pass body-text fragments that happen to contain keywords.

**Always isolate the target block before matching:**

1. **Detect format**: check first page for A&A pattern (author superscripts + "Affiliations can be found after the references" → scan **only** the last 3–5 pages; otherwise extract **only** the header block before ABSTRACT)
2. For non-A&A papers: find `ABSTRACT` boundary and extract only the text above it (the header block containing authors and affiliations)
3. For A&A papers: extract only the last 3–5 pages (affiliations appear after References)
4. **Only then**, within the isolated block, match `^\d+[A-Z]` or `^\d+\s+[A-Z]` patterns
5. Validate with institution keyword list (this is a secondary check, not the primary filter)
6. Clean CamelCase with `(?<=[a-z])(?=[A-Z])` regex
7. Join with `; ` separator

**False-positive detection**: after extraction, scan each result for telltale body-text markers:
- Contains parentheses with author names: `(Tully et al`, `(Pintore et al`
- Contains "Note—", "Fig.", "Table", "Section"
- Is a sentence fragment (>50 chars ending in a period and reading as prose)
- Contains only a partial institution name (e.g., "ESO programmes" instead of "European Southern Observatory")

If any affiliation fails these checks, re-extract with stricter block isolation.

8. If automated extraction still yields garbage after block isolation, read specific pages manually (use `doc[p].get_text('text')` for each page) and hand-extract the numbered institution lines.

## Quality Self-Check

After extraction, verify:
- **Pass 1 (false positives)**: no affiliation contains parenthetical author names like "(Tully et al", "(Pintore et al", or prose markers ("Note—", "Fig.", "Table"). If found, you matched body text — tighten block isolation and re-extract.
- **Pass 2 (format)**: No line contains 25+ consecutive non-space letters
- **Pass 3 (validity)**: Each affiliation contains at least one institution keyword
- **Pass 4 (completeness)**: No affiliations are shorter than 10 characters
- **Pass 5 (dedup)**: No affiliations are duplicated

If Pass 1 fails, do NOT use the results. Re-isolate the block — the false positive is a signal that your regex ran against body text, not just the affiliation block.
