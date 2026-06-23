# Browser-Based arXiv Search Fallback

When the arXiv API (`export.arxiv.org`) returns "Rate exceeded." or empty responses, use the
browser tools (`browser_navigate` + `browser_console`) to search and extract results from
the arXiv search page.

## When to Use

- API returns empty XML with no entries (not a genuine zero-result query)
- API returns "Rate exceeded." text
- Multiple consecutive API timeouts
- `curl` to `export.arxiv.org` hangs or returns empty

## Step 1: Navigate to Search Results

```
browser_navigate url="https://arxiv.org/search/?query=<URL-ENCODED QUERY>&searchtype=all&order=-announced_date_first"
```

Example:
```
https://arxiv.org/search/?query=VY+Scl+cataclysmic&searchtype=all&order=-announced_date_first
```

## Step 2: Extract Results via browser_console

Run this JavaScript in `browser_console`:

```javascript
(() => {
    const results = [];
    document.querySelectorAll('li.arxiv-result').forEach(li => {
        const id = li.querySelector('a[href*="/abs/"]')?.textContent?.trim() || '';
        const title = li.querySelector('p.title')?.textContent?.trim() || '';
        const authors = [...li.querySelectorAll('p.authors a')]
            .map(a => a.textContent.trim()).join(', ');
        const date = li.textContent.match(/Submitted\s+\d+\s+\w+,\s+\d{4}/)?.[0] || '';
        const abstract = li.querySelector('span.abstract-full')?.textContent?.trim() || '';
        const subject = li.querySelector('.primary-subject')?.textContent?.trim() || 
                       li.textContent.match(/(?:astro-ph|physics)\.\w+/)?.[0] || '';
        results.push({id, title, authors, date, abstract: abstract.substring(0, 300), subject});
    });
    return JSON.stringify(results.slice(0, 10), null, 2);
})()
```

## Step 3: For More Results

Scroll down: `browser_scroll direction="down"`, then re-run the extraction script.

Change the page size by interacting with the "results per page" dropdown (defaults to 50).

## Notes

- The page loads results as static HTML — no JavaScript rendering required for the result list
- `li.arxiv-result` is the container for each paper
- `span.abstract-full` contains the full abstract text if "Show abstracts" is selected
- `citation_author` meta tags are more reliable than DOM `p.authors` for individual paper pages, but for search results DOM parsing of `p.authors a` works well
- Subjects appear as span text or can be extracted from the text content via regex
