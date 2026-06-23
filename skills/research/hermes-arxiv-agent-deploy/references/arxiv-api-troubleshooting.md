# arXiv API Troubleshooting for hermes-arxiv-agent

## Symptom: monitor.py hangs with no output

When `python3 monitor.py` runs for 2+ minutes with zero stdout, the script is likely stuck in the arXiv API retry loop (429 → wait 60s → retry → 429 → wait 120s → …). Python's default stdout buffering means you won't see the `[WARN]` messages until the process finishes or is killed.

### Step 1: Confirm the process is alive and check its connections

```bash
ps aux | grep monitor.py | grep -v grep
lsof -p <PID> 2>/dev/null | grep -E 'TCP|ESTABLISHED'
```

If `lsof` shows `TCP *:*->*:* (ESTABLISHED)` to port 7897 or similar, the script is waiting on a network response (likely through a local proxy).

### Step 2: Test the arXiv API directly

```bash
curl -v --max-time 15 "https://export.arxiv.org/api/query?search_query=all:LLM+AND+all:quantization&max_results=1" 2>&1 | tail -15
```

Key things to look for:
- `HTTP/2 429` + body `Rate exceeded.` → API is rate-limiting your IP
- `HTTP/2 503` → API is temporarily overloaded (not rate-limiting). The built-in retry in `monitor.py` handles this — wait for the retry backoff to complete. Do not kill the process.
- `HTTP/2 200` + valid XML → API is working, the script has a different problem
- Empty response or timeout → network/proxy issue

### Step 3: Check if a proxy is involved

```bash
lsof -p <PID> 2>/dev/null | grep -E 'localhost:\d+'
```

A connection to `localhost:7897` (Clash/V2Ray) or `localhost:1080` means the request is going through a local proxy. The proxy's exit IP may be shared with other users who also hit arXiv, triggering rate limits faster.

### Step 4: Decide — wait or kill

- If API returns 429: **wait at least 5 minutes** before retesting. Rate limits can persist for 60–90 minutes after the first 429 response. A 120s sleep is NOT sufficient when the limit has been triggered multiple times.
- If API returns 503: this is transient server overload (not rate-limiting). The built-in retry backoff (60s/120s/180s) in `monitor.py` is usually sufficient. If 503 persists across all 3 built-in retries, wait 60s and re-run `monitor.py` with a fresh terminal invocation.
- If API returns 200 but script is still hanging: the script may be stuck on a PDF download. Kill with `kill <PID>`.
- If API times out: network issue. Kill the script.

**Critical insight — rate limit persistence**: arXiv rate limits are IP-based and can persist for over an hour after the first 429 response. Browsing `arxiv.org/search` (HTML) continues to work because browser tools run from a different IP, but this does NOT help — the HTML search index does not return the same recent results as the API, and any data extraction attempt adds more requests that extend the rate limit window. Alternative approaches (Semantic Scholar API, arXiv mirrors like `cn.arxiv.org`, browser scraping of search results) ALL route back to the same `export.arxiv.org` backend and fail with 429.

**Exception — RSS feed remains accessible**: The arXiv RSS feeds are served from a different hostname (`rss.arxiv.org`) and are NOT subject to the same rate-limiting as `export.arxiv.org/api/query`. When the API returns 429 but `curl https://rss.arxiv.org/rss/astro-ph.SR` returns 200, you can use the RSS feed as a lightweight paper-discovery fallback. This does not replace the full `monitor.py` pipeline (no PDF download, no Excel tracking, no `crawled_ids` maintenance), but it can reliably answer the question: "Are there genuinely no new papers, or is the API just blocking us?" See the RSS fallback procedure below.

### RSS Feed Fallback (paper discovery only)

When `export.arxiv.org/api/query` is rate-limited but `rss.arxiv.org` is reachable:

1. Fetch the RSS feeds for the monitored categories:
   ```bash
   curl -s "https://rss.arxiv.org/rss/astro-ph.SR" -o /tmp/rss_sr.xml
   curl -s "https://rss.arxiv.org/rss/astro-ph.EP" -o /tmp/rss_ep.xml
   curl -s "https://rss.arxiv.org/rss/astro-ph.HE" -o /tmp/rss_he.xml
   ```

2. Parse with Python — use `xml.etree.ElementTree` to extract `<item>` elements. Key fields:
   - `<title>` — paper title
   - `<link>` — arXiv abstract URL (extract ID with regex `(\d{4}\.\d{4,5})`)
   - `<description>` — contains announce type and abstract (extract with regex `Abstract:\s*(.+?)(?:\n\n|\Z)`)
   - `<dc:creator>` — author list
   - `<pubDate>` — publication date
   - `<arxiv:announce_type>` — "new", "cross", or "replace" (only "new" announcements should be considered)

3. Filter by announce type (`new` only), then by keywords using substring matching on title+abstract. The monitor.py keyword query uses arXiv's full-text search (tokenized, stemmed), so simple substring matching is an approximation — it may miss some matches or produce false positives. For the keyword pattern `(all:"cataclysmic variables" OR (all:accretion AND all:binary) OR ((all:tilt OR all:tilted OR all:elliptical) AND all:disk))`, use:
   - `"cataclysmic variable" in text.lower()`
   - `"accretion" in text.lower() and "binary" in text.lower()`
   - `any(t in text.lower() for t in ["tilt", "tilted", "elliptical"]) and "disk" in text.lower()`

4. Check matching papers against `crawled_ids.txt` and Excel IDs to find truly new ones.

5. **Limitations**: RSS feed does not support the full arXiv API query syntax (no `AND`/`OR` logical operators, no `cat:` category filters). Category filtering is done by which feed you fetch, not by RSS query. Keyword matching is approximate. PDF download still requires `arxiv.org` main site (which usually remains accessible even when the API is down). The RSS feed is read-only — it cannot update `crawled_ids.txt`, download PDFs, or write to Excel. It is only a **verification tool** to distinguish "API blocked" from "genuinely empty."

### Step 5: Re-run after cooldown

After confirming the API responds with 200:

```bash
# Wait 300s then retry — rate limits can persist 60+ minutes,
# so err on the side of longer waits rather than shorter ones
sleep 300 && cd /Users/li/AI/CV/hermes-arxiv-agent && python3 monitor.py 2>&1
```

Use terminal timeout of at least 600s.

**Pre-flight check**: Before running `monitor.py`, always test the API with a tiny query first:
```bash
curl -s -w "\nHTTP_CODE:%{http_code}" --max-time 15 -A "Mozilla/5.0" "https://export.arxiv.org/api/query?search_query=all:accretion&max_results=1" 2>&1 | tail -3
```
If this returns 429, do NOT run `monitor.py` — it will waste 6+ minutes in retry sleeps. Wait and retest instead.

⚠️ **Pre-flight false positive**: A 200 from this minimal query does NOT guarantee the production query will succeed. arXiv may rate-limit complex multi-keyword queries even when a trivial `max_results=1` query passes. If the pre-flight returns 200 but `monitor.py` hits 429 on all retries, the rate limit was likely triggered by query complexity — follow the retry steps below despite the passing pre-flight.

If the retry also fails with 429, wait 420s (7 minutes) and try once more. After two failed retries, fall through to the fallback procedure.

## Symptom: "No new papers" but you saw 429 errors

If the script retries through 429s and eventually gets a 200 response, it may return 0 papers. This can be a genuine result OR a garbled query. Two things to check:

### 1. Double-encoding in search_keywords.txt

The file stores already URL-encoded queries. `monitor.py` applies `urllib.parse.quote()` again, turning `%28` into `%2528`. The arXiv API receives garbage and returns no matches.

Check:
```bash
cat /Users/li/AI/CV/hermes-arxiv-agent/search_keywords.txt | head -3
```

If you see `%` signs in the keywords, the query is pre-encoded and will be double-encoded by the script. Fix: either store raw keywords, or patch the script to skip encoding when `%` is present.

### 2. Verify with a manual query

Run the raw (non-double-encoded) query yourself:
```bash
curl -s "https://export.arxiv.org/api/query?search_query=all:YOUR+TOPIC&max_results=3&sortBy=submittedDate&sortOrder=descending" | head -30
```

If this returns papers but the script didn't find them, the double-encoding bug is the cause.

## Symptom: monitor.py completes but Excel viewer data is stale

If `monitor.py` finishes but `viewer/papers_data.json` doesn't reflect new data:

1. Check if `papers_record.xlsx` was actually updated: `ls -la /Users/li/AI/CV/hermes-arxiv-agent/papers_record.xlsx`
2. Rebuild viewer data manually: `python3 viewer/build_data.py`
3. If pending papers exist (missing affiliations/summary_cn), the viewer may have been built before LLM processing completed. Always run `build_data.py` after the agent finishes filling in affiliations and summary_cn.

## Symptom: arXiv API completely unreachable (TCP timeout)

When the arXiv API host resolves (DNS OK) but the TCP connection itself times out, this is a different failure mode from rate-limiting (429). The script will hang until its own timeout, and no amount of waiting/retrying will help — the network path is down.

### Diagnosis

```bash
curl -sv --max-time 20 "https://export.arxiv.org/api/query?search_query=all:electron&start=0&max_results=1" 2>&1 | head -15
```

Key signals:
- `* Trying <IP>:443...` → `* Connection timed out after 20000 milliseconds` → API is unreachable from this network
- No HTTP response at all (not even 429) → this is NOT rate-limiting
- `export.arxiv.org canonical name = s.sni.global.fastly.net` followed by TCP timeout → arXiv is behind Fastly CDN and the CDN edge IP (commonly 151.101.199.x) is blocked or unreachable from this network path. This is a DNS-resolution-OK-but-egress-blocked pattern, common from certain regions. Do not retry — the network path is down at the CDN level.

### Fallback procedure when API is persistently rate-limited or down

If after two full `monitor.py` runs the arXiv API is still returning 429, OR if the API is completely unreachable (TCP timeout), stop retrying and switch to the fallback procedure. Continuing to retry burns the cron window without producing useful results.

The full fallback procedure — including the structured diagnostic table pattern, Excel integrity check, viewer data rebuild, and pending state sync — is documented in `references/daily-cron-workflow.md` under "Graceful Fallback When monitor.py Cannot Run".

Key reporting distinction:
- **429 rate-limiting**: report header `⚠️ arXiv API 限流，今日无法检索新论文`
- **TCP timeout (no HTTP response)**: report header `⚠️ arXiv API 连接超时，今日无法检索新论文`
- Both cases: the `0 new papers` result is a **false negative** — it does NOT mean no new papers exist, only that we couldn't reach the API to find out.

## Quick diagnostic cheat sheet

| Symptom | First check | Then |
|---------|------------|------|
| Script hangs 2+ min, no output | `lsof -p <PID>` for TCP connections | `curl -v` test on arXiv API |
| curl shows TCP timeout (no HTTP response) | API is unreachable — not rate-limiting | Run fallback procedure, report with note |
| API returns 429 | Wait 3–5 min, re-test with curl | Don't kill — let cooldown happen |
| API returns 503 | Transient server overload | Built-in retry handles it — don't kill |
| API returns 429 after 2+ full retries | Rate limit is persistent — stop retrying | Fall back; use RSS feed to check for new papers |\n| API returns 200 but 0 papers | Check `search_keywords.txt` for `%` | Test raw query manually |
| Script finishes fast, 0 papers | Could be genuine (weekend/holiday) | Check arxiv.org/list/<cat>/new in browser |
| `papers_record.xlsx` missing | First run — no Excel yet | Normal, script creates it |
| Viewer data stale | `build_data.py` not run after LLM fill | Run `python3 viewer/build_data.py` |
