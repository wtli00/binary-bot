# Mass Cross-Linking: Batch Assignment by Source Directory

When a wiki has 100+ raw papers with many orphans, manual assignment is too slow.
This document describes the batch-assignment technique used to go from 40/200
linked to 192/200 linked in a single session.

## When to Use

- 100+ raw papers, >50% orphans
- Raw papers organized in subdirectories that encode topic (e.g., `tidal instability/`, `X-ray of VY Scl/`)
- Existing concept pages that cover broad themes

## Method

### 1. Map source subdirectories to concept pages

Read each orphan paper's `source_url` frontmatter line to extract the source
subdirectory. Build a mapping dict:

```python
MAPPING = {
    'tidal instability': 'cv-superhumps',
    'X-ray of VY Scl': 'cv-xray-observations',
    'nova-like high state outburst': 'cv-state-transitions',
    'outburst': 'accretion-disk-instabilities',
    'main references': 'cataclysmic-variables',
    'system parameter': 'cataclysmic-variables',
    'RCONMCV': 'cataclysmic-variables',  # fallback for papers without subdir
}
```

Papers with no match (`(root)`, `microlensing`) need individual decisions.
Domain-irrelevant papers (chemistry textbooks, microlensing in an astronomy wiki)
should be explicitly skipped.

### 2. Batch-edit concept pages

For each concept page, append an "Additional References" section with wikilinks
to all newly assigned papers. Update the frontmatter `sources:` list and bump
the `updated:` date.

```python
new_section = "\n\n## Additional References\n\n"
for p in assigned_papers:
    dn = display_name(p)
    new_section += f"- [[raw/papers/{p}|{dn}]]\n"
```

Group papers by source directory for readability in large batches (>20 papers).

### 3. Verify and iterate

After the batch edit, re-scan for orphans. Some papers will be missed due to:
- Regex mismatches on special filename characters (use `[^\]]+`, not `[\w\-.+%() ]`)
- Frontmatter-only references that weren't counted as links
- Papers in subdirectories not covered by the initial mapping

Do a second pass to catch these. Typically 60% coverage on first pass, 95%+
after second pass with bug fixes.

### 4. Don't try for 100%

Some papers genuinely don't belong in any concept page:
- Non-domain papers ingested by accident (chemistry in an astronomy wiki)
- Papers already covered by a dedicated single-paper concept page
- Completely unrelated fields (microlensing papers in a CV wiki)

Targeting 95%+ is sufficient. The remaining <5% are deliberate exclusions.

## Pitfalls

- **Regex character class bug**: `[\w\-.+%() ]` misses `&` in filenames like
  `Warner&Citter1974`. Always use `[^\]]+` (anything except `]`) for wikilink
  target matching.
- **Frontmatter sources are invisible**: The `get_all_existing_links()` scan
  only checks body wikilinks. Papers that appear only in frontmatter `sources:`
  lines will show as false orphans. Fix by adding body wikilinks.
- **Duplicate sources in frontmatter**: When doing a second pass, only add
  body wikilinks — don't re-add to frontmatter sources or you'll get duplicates.
- **Skipping irrelevant papers is correct**: Don't force-link microlensing
  papers into an astronomy CV wiki. It's better to have 5 deliberate skips
  than 5 nonsense links.
