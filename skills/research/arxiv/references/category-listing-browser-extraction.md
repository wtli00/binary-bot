# Browser-Based arXiv Category Listing Extraction

Use the browser to extract paper metadata from arXiv **category listing pages**
(e.g., `arxiv.org/list/astro-ph.SR/new`). This is **faster and more reliable** than
the API when the API rate-limits or times out, and it gives you every new paper in a
category in a single call.

**When to prefer this over the search-page fallback:** The user asks "what's new today
in my field?" rather than "find papers about topic X". Category listings are organized
by research field and date.

## DOM Structure (different from search results page!)

The listing page uses `<dl>` (description list) with `<dt>`/`<dd>` pairs, NOT
`li.arxiv-result`. CSS class selectors (`.list-title`, `.list-authors`) found on
individual paper abstract pages do **not** exist on the listing page. The listing
page relies on **plain text labels** ("Title:", "Authors:", "Subjects:", "Comments:")
inside the `<dd>` text content.

## Step 1: Navigate

```
browser_navigate url="https://arxiv.org/list/<category>/new"
```

Common astrophysics categories:
- `astro-ph.SR` — Solar & Stellar (CVs, binaries, stellar accretion)
- `astro-ph.HE` — High-Energy (X-ray binaries, AGN, GRBs, compact objects)
- `astro-ph.GA` — Galaxies
- `astro-ph.CO` — Cosmology

## Step 2: Extract All Papers

The page has three sections: **New submissions**, **Cross-lists**, **Replacements**.
All entries are in `<dl><dt>...<dd>...</dd></dt></dl>` pairs.

```javascript
// Run in browser_console
(() => {
    const out = [];
    document.querySelectorAll('dl dt').forEach((dt) => {
        // arXiv ID from dt element
        const idLink = dt.querySelector('a[href*="/abs/"]');
        const id = idLink ? idLink.textContent.trim() : '';
        
        // The dd element contains all metadata as plain text
        const dd = dt.nextElementSibling;
        if (!dd) return;
        const text = dd.textContent;
        
        // Extract fields with regex (no CSS classes available on listing page)
        const titleMatch = text.match(/Title:\s*(.+?)(?=\n\s*(Authors|Comments|Subjects|$))/s);
        const title = titleMatch ? titleMatch[1].trim().replace(/\s+/g, ' ') : '';
        
        const authorsMatch = text.match(/Authors?:\s*(.+?)(?=\n\s*(Comments|Subjects|$))/s);
        const authors = authorsMatch ? authorsMatch[1].trim().replace(/\s+/g, ' ') : '';
        
        const subjectsMatch = text.match(/Subjects?:\s*(.+?)(?=\n\s*(Cite|Journal-ref|$))/s);
        const subjects = subjectsMatch ? subjectsMatch[1].trim() : '';
        
        out.push({id, title, authors: authors.substring(0, 200), subjects});
    });
    return JSON.stringify(out);
})()
```

This returns ALL sections together (New + Cross-lists + Replacements). The sections
are visually separated by `<h3>` headings on the page; entries at positions after
"Cross-listing" or "Replacement" headings belong to those sections.

## Step 3: Filter to Section

To identify which section an entry belongs to, scan by `dd.textContent` position:

```javascript
// For New Submissions only (entries before the first "Cross" heading):
// Entries 0..N where N = count of <dt> before "Cross-listing" <h3>
```

Alternatively, just extract all and note that cross-lists and replacements have the
original submission date (not today) in their arXiv ID prefix.

## Pitfalls

- **CSS class selectors don't work**: `.list-title`, `.list-authors`, `.list-subjects`
  are NOT present on listing page `<dd>` elements. Use text regex as shown above.
- **Title spills into authors**: When the regex doesn't match correctly, the title
  field may contain author names concatenated. Rewrite the regex to be greedier
  on the title match boundary.
- **Replacements are not "new today"**: Look at arXiv ID prefix (`2605.` = May 2026).
  Replacements have older prefixes (e.g., `2604.`, `2512.`). Cross-lists have mixed
  dates.
- **Variable name collision**: When re-running in `browser_console`, wrap in IIFE
  `(() => { ... })()` to avoid "Identifier already declared" errors.
- **Too many entries truncated**: `browser_snapshot` may truncate after ~700 lines.
  Use `browser_console` JS extraction instead for full results — it returns all
  entries regardless of snapshot truncation.
