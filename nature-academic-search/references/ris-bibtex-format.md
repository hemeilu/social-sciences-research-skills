# RIS and BibTeX Format Specifications

## RIS Format

RIS is the standard import format for EndNote, Zotero, and most reference managers.

### Journal article template
```
TY  - JOUR
AU  - Last, First
AU  - Last2, First2
TI  - Article Title
JO  - Journal Name (full)
JA  - Journal Abbreviation
PY  - 2024
VL  - 10
IS  - 3
SP  - 123
EP  - 145
DO  - 10.1234/example
UR  - https://doi.org/10.1234/example
AB  - Abstract text
KW  - keyword1
KW  - keyword2
ER  -
```

### CrossRef-to-RIS field mapping

| CrossRef field | RIS tag | Notes |
|---|---|---|
| `title` | `TI  -` | Title |
| `author` | `AU  -` | Last, First format |
| `container-title` | `JO  -` | Full journal title |
| `published` | `PY  -` | Extract year only |
| `volume` | `VL  -` | Volume |
| `issue` | `IS  -` | Issue |
| `page` | `SP  -` / `EP  -` | Split on `-` |
| `abstract` | `AB  -` | Abstract |
| `DOI` | `DO  -` | DOI |
| `URL` | `UR  -` | URL |

### RIS record separator
Each record must end with `ER  -` followed by a blank line.

## BibTeX Format

### Journal article template
```bibtex
@article{smith2024,
  author  = {Last, First and Last2, First2},
  title   = {Article Title},
  journal = {Journal Name},
  year    = {2024},
  volume  = {10},
  number  = {3},
  pages   = {123--145},
  doi     = {10.1234/example},
  url     = {https://doi.org/10.1234/example},
  abstract = {Abstract text}
}
```

### Citation key convention
- Use `firstauthorYEAR` format, lowercase: `smith2024`
- If duplicate keys: append `a`, `b`: `smith2024a`

### CrossRef-to-BibTeX field mapping

| CrossRef field | BibTeX field | Notes |
|---|---|---|
| `title` | `title` | Wrap in `{...}` to preserve case |
| `author` | `author` | `Last, First and Last, First` |
| `container-title` | `journal` | Full journal title |
| `published` | `year` | Extract 4-digit year |
| `volume` | `volume` | |
| `issue` | `number` | |
| `page` | `pages` | Replace `-` with `--` |
| `abstract` | `abstract` | |
| `DOI` | `doi` | |

### Required fields by entry type

**`@article`**: author, title, journal, year
**`@book`**: author/editor, title, publisher, year
**`@inproceedings`**: author, title, booktitle, year
**`@phdthesis`**: author, title, school, year

### BibTeX cleaning rules
- Remove unescaped `&` in author fields (replace with `\&`)
- Wrap titles with special characters in `{...}`
- Strip HTML tags from abstract
- Ensure consistent author separator: ` and `
- Sort entries alphabetically by citation key

## ENW (EndNote Tagged) Format

ENW uses percent-tagged fields for EndNote import. Supported by EndNote desktop and EndNote Web.

### Journal article template
```
%0 Journal Article
%T Article Title
%A Last, First
%A Last2, First2
%J Journal Name
%V 10
%N 3
%P 123-145
%D 2024
%R 10.1234/example
%U https://doi.org/10.1234/example
%X Abstract text
```

### CrossRef-to-ENW field mapping

| CrossRef field | ENW tag | Notes |
|---|---|---|
| `title` | `%T` | Title |
| `author` | `%A` | Last, First format; one per author |
| `container-title` | `%J` | Full journal title |
| `volume` | `%V` | Volume |
| `issue` | `%N` | Issue |
| `page` | `%P` | Pages |
| `published` | `%D` | Year only |
| `DOI` | `%R` | DOI |
| — | `%U` | URL (derived from DOI) |
| `abstract` | `%X` | Abstract |

### EndNote import instruction

In EndNote: File > Import > File, choose the `.enw` file, set Import Option to EndNote generated XML or Tagged format, then import.

## Text Escaping (ris_escape)

Applied to all free-text fields (TI, AU, JO, AB, KW) in RIS and ENW output:

- HTML tags stripped: `<sup>1</sup>` → `1`
- Whitespace normalized: multiple spaces/newlines → single space
- Leading/trailing whitespace trimmed
- Abstract truncated to 500 chars in RIS/ENW to keep records compact

## Format Selection Guide

| User says | Use format |
|---|---|
| "EndNote", ".enw" | ENW (EndNote tagged) or RIS |
| "Zotero" | RIS (Zotero imports RIS natively) |
| "LaTeX", "BibTeX", "Bib" | BibTeX (.bib) |
