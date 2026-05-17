# Workflow 4: Citation File Management

**Purpose:** Download and convert citation files.

**Uses:** `scripts/format-converter.py` — CrossRef downloader with .ris/.bib/.enw output.

## Procedure

1. **Identify papers** — by DOI or search query.
2. **Download** via format-converter:
   ```bash
   # CrossRef (by DOI)
   python scripts/format-converter.py --doi 10.1257/aer.20161500 --format ris

   # Batch from file
   python scripts/format-converter.py --input refs.txt --format ris
   ```
3. **Convert format** as needed: `.ris` (EndNote/Zotero), `.bib` (BibTeX/LaTeX), `.enw` (EndNote).
   Format specifications: [RIS and BibTeX Format](../ris-bibtex-format.md).
4. Save to `./references/` directory.
5. Verify output count matches input.

## refs.txt Format

```
DOI:10.1257/aer.20161500
DOI:10.1093/qje/qjy006
DOI:10.1017/S0003055418000357
# Lines starting with # are comments
```

## Error Modes

- **Script failure (2x):** fall back to manual .ris/.bib generation from MCP-fetched metadata.
- **DOI not found in CrossRef:** suggest verifying DOI spelling.
