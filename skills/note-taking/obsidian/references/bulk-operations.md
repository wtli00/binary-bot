# Bulk File Operations in Obsidian Vault

## Bulk Rename (e.g., strip prefix/suffix)

When renaming many files at once in an Obsidian vault, internal links break.
Always follow this two-phase workflow:

### Phase 1: Rename files

Use `find` + `mv` in `terminal`. Example — strip `prefix-` from all files:

```bash
cd /path/to/vault
find . -name 'prefix-*' -type f -print0 | while IFS= read -r -d '' file; do
    dir=$(dirname "$file")
    base=$(basename "$file")
    newbase="${base#prefix-}"
    mv -n "$file" "$dir/$newbase"
done
```

- `-print0` + `IFS= read -r -d ''` handles spaces, special chars, unicode in filenames.
- `${base#prefix-}` strips the prefix.
- `mv -n` prevents accidental overwrites.

### Phase 2: Update internal references

Use `execute_code` with Python regex (not sed — too fragile for multi-pattern replacement):

```python
import re, os

for root, dirs, files in os.walk(vault_path):
    dirs[:] = [d for d in dirs if d != '.obsidian']
    for f in files:
        if not f.endswith('.md'):
            continue
        filepath = os.path.join(root, f)
        with open(filepath, 'r') as fh:
            content = fh.read()
        original = content
        content = re.sub(r'\[\[prefix-', '[[', content)   # wikilinks
        content = re.sub(r'\]\(prefix-', '](', content)    # markdown links
        if content != original:
            with open(filepath, 'w') as fh:
                fh.write(content)
```

### Pitfalls

- **Don't use sed** — filenames with spaces, unicode, or special chars break sed.
- **Don't skip the reference-update phase** — broken wikilinks silently degrade the vault.
- **Check for conflicts first** — `mv -n` is safe but silent. Verify with `find ... -name 'prefix-*' | wc -l` after rename (should be 0).
- **Obsidian needs restart** after bulk renames if graph/backlinks look stale.
