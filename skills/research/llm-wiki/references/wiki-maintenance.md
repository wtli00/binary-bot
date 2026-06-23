# Wiki Maintenance Patterns

Recurring maintenance operations and their pitfalls, learned from live wiki sessions.

## Deduplication Workflow

When raw/papers/ contains duplicate files (same paper, different filenames):

1. **Identify duplicates** via SHA256 (exact match) AND body-content fingerprint (first 2000 chars after frontmatter).
2. **For each group**, decide which to keep:
   - Prefer the `vy-` prefixed name (namespaced to the source batch)
   - Prefer the shorter/cleaner name over "copy 2" or verbose names
   - Check which variant is referenced by more wiki pages
3. **Update ALL references** before deleting: frontmatter `sources:`, body `[[wikilinks]]`, provenance `^[raw/papers/...]`.
4. **Delete** the duplicate file.
5. **Verify**: scan all wiki pages for any remaining references to the deleted filename.
6. **Check for prefix accumulation** if the rename involved adding a prefix.

## source_url Field Management

The `source_url` field in raw/ frontmatter records where the PDF came from. Rules:

- **Do NOT normalize all paths to one directory.** PDFs may come from multiple source directories. The source_url records provenance.
- **To find actual PDF location:** read the symlink target in `raw/papers/pdf/` via `os.readlink()`. This is ground truth.
- **When relocating PDFs:** (1) copy actual files to new location, (2) update source_url per-file based on symlink targets, (3) verify each file individually — do NOT blanket-replace with a single path template.
- **Remote URLs** (arxiv, ADS, etc.) are valid source_url values — don't convert them to local paths.

## Cross-Reference Repair

When wiki pages have broken or missing links:

1. **Audit**: scan all pages for `[[wikilinks]]` → check target exists (page or raw file).
2. **Orphan detection**: find pages with zero inbound links from other pages.
3. **Fix orphans**: add cross-references from related concept pages in their "Related Pages" section.
4. **Frontmatter `sources:`** entries must point to existing raw files.
5. **Provenance markers** ^[raw/papers/...] must point to existing raw files.

### Automated Link Verification

Run `scripts/verify-wikilinks.py` to check all wikilinks in concepts/ and queries/ resolve:
```
cd $WIKI_PATH && python3 scripts/verify-wikilinks.py
```

The script uses Obsidian-style basename matching: [[cv-superhumps]] resolves to any .md file
named cv-superhumps anywhere in the vault. It exits with code 1 if broken links are found.

### Cross-Linking Completeness Checklist

After adding new queries or concepts, verify cross-linking completeness:

1. Every concept page should have a Related Pages or See Also section linking to:
   at least 2 other concept pages, and all relevant query pages (with queries/ prefix)
2. Every query page should have a See Also section linking to:
   all relevant concept pages, and all other related query pages (with queries/ prefix)
3. Queries prefix rule: when linking to a query page, ALWAYS use [[queries/page-name]].
   Bare [[page-name]] will only resolve if there's a concept with that name.
   Queries need the explicit path prefix since they live in a subdirectory.
4. No self-links: a page should never link to itself.
5. Index completeness: after adding any cross-link, verify the link resolves by running
   the verification script.

### Index Domain Grouping

When the wiki spans multiple domains (e.g., CV accretion disks + AGN BLR), group concepts
in index.md under sub-headings by domain. Queries can remain in a single flat list
since they often span domains.

## Paper File Renaming

When a raw paper file has a non-standard name (e.g., verbose descriptive title instead of `Author+Year+ShortTitle` convention) and needs renaming:

1. **Rename both files**: the `.md` in `raw/papers/` AND the `.pdf` in `raw/papers/pdf/`
2. **Update frontmatter `source_url`** in the `.md` file to point to the new PDF name
3. **Update the PDF link** in the `.md` body (the `[📄 PDF: ...](pdf/...)` line)
4. **Search the ENTIRE wiki** for references to the old filename:
   - `sources:` frontmatter entries in concept pages
   - `[[raw/papers/old-name.md]]` wikilinks in body text
   - Provenance markers `^[raw/papers/old-name.md]`
5. **Update all references** to the new filename
6. **Verify**: `search_files` for any remaining occurrences of the old filename across all `.md` files
7. **Log** the rename in `log.md`

**Naming convention**: `vy-Author+Year+Short_descriptive_title.md` for VY Scl papers, `Author+Year+ShortTitle.md` for general papers. The prefix matches the source batch directory.

**Pitfall — spaces in filenames**: Wiki filenames should use underscores, not spaces. If the old filename has spaces (e.g., `"SPH simulations of negative (nodal) superhumps- a parametric study.md"`), the new name must use underscores: `Wood+2009+SPH_simulations_of_negative_nodal_superhumps.md`.

## PDF Link Format in Frontmatter

The `source_url` field is a YAML string value. In Obsidian, URLs with `https://` scheme are auto-linked in Properties. `file:///` paths may or may not render as clickable depending on the editor. The user's preference is to keep absolute `file:///` paths — do NOT change to relative paths without explicit instruction.

## Batch Prefix Stripping (raw/papers/ namespace fix)

When raw paper files lose their namespace prefix (e.g., `vy-` stripped from filenames during
batch dedup) but concept page frontmatter and body wikilinks still use the old prefixed
references, use a single `sed` pass to fix all references at once:

```bash
cd $WIKI_PATH
sed -i '' 's|raw/papers/vy-|raw/papers/|g' concepts/*.md queries/*.md
```

Verify after: `grep -c 'raw/papers/vy-' concepts/*.md queries/*.md` should return all zeros.

This is safe because the replacement only affects the `raw/papers/vy-` pattern — tags,
wikilinks to pages, and concept filenames with `vy-` (like `vy-scl-stars`) are untouched.

**Pitfall**: Always verify with the verification script after this operation — some references
may have been double-prefixed (`vy-vy-`) from earlier rename cycles.

## Robust Orphan Paper Detection

When finding raw papers with no incoming links from concepts/queries/index, regex-based
approaches fail on filenames with spaces, `&`, `'`, Unicode, and other special characters.
Use fixed-string grep (`grep -F`) instead:

```bash
cd $WIKI_PATH
for f in raw/papers/*.md; do
  basename_no_ext="${f%.md}"
  basename_no_ext="${basename_no_ext#raw/papers/}"
  if ! grep -rqlF "$basename_no_ext" concepts/ queries/ index.md > /dev/null 2>&1; then
    echo "UNCITED: $f"
  fi
done
```

The `-F` flag treats the search string as a literal, fixed string — no regex interpretation.
This correctly handles filenames like `Warner&Citter1974-VY Scl and the Z Cam phenomenon.md`.

**Non-CV papers**: Some raw papers may be from unrelated domains (microlensing, statistics
textbooks, hot subdwarfs). These are intentionally uncited — filter them out with a known
set of non-domain filenames before reporting results to the user.

### Content-Level Paper Classification for Domain Filtering

When the user challenges the orphan list, don't trust filenames alone — verify with content.
Read the first ~2000 characters of each uncited paper and check for domain-specific keywords:

```python
cv_keywords = ['cataclysmic', 'dwarf nova', 'novalike', 'superhump',
               'accretion disk', 'white dwarf', 'vy scl', 'su uma',
               'polar', 'intermediate polar', 'z cam', 'disk instability']

for paper in uncited:
    head = read_first_2000_chars(paper).lower()
    if any(kw in head for kw in cv_keywords):
        print(f"CV PAPER: {paper}")  # should be linked
    else:
        print(f"NON-CV: {paper}")     # intentionally uncited
```

This catches papers whose filenames are ambiguous (e.g., "Alcock+1993+starML.md" sounds like
microlensing, and content confirms it IS microlensing — not a CV paper despite being in a
CV wiki). Always present the results with this content-level classification when the user
questions why certain papers aren't linked.

## Batch-Adding Uncited Papers to Concept Pages

When 20+ orphan papers need linking, batch by topic rather than adding one by one:

1. **Group uncited papers** by research theme from their filenames:
   - Superhump theory/papers → cv-superhumps.md
   - Tilted disk observations → accretion-disk-tilt-warp.md
   - Stunted outbursts/flares → cv-state-transitions.md
   - Individual CV systems → cataclysmic-variables.md
   - Disk instability/DN → accretion-disk-instabilities.md
   - VY Scl discovery/classification → vy-scl-stars.md

2. **Patch each concept page's "Supplementary References"** section with a new subsection
   containing grouped wikilinks. Use descriptive subsection headers:

   ```markdown
   ## Supplementary References

   ### Superhump Theory & Modeling
   - [[raw/papers/Lubow+2026+eccentric_disk_model_SH.md|Lubow+2026]] — Eccentric disk model for superhumps
   - [[raw/papers/Vallet+2026+retrograde_apsidal_NSH.md|Vallet+2026]] — NSH from retrograde apsidal precession
   ```

3. **Add papers to frontmatter `sources:`** list on the concept page if not already present.

4. **Verify**: re-run the orphan detection script — only intentionally uncited papers
   should remain.

5. **Update log.md** with the batch link operation.
