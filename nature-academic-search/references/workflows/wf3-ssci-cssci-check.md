# Workflow 3: SSCI/CSSCI Index Check

**Purpose:** Verify journal index status (SSCI, CSSCI, A&HCI, Scopus Q1/Q2).

## Steps

1. Extract journal names from user input or reference list.
2. Search CrossRef for journal metadata (ISSN, publisher).
3. For SSCI: check `mjl.clarivate.com` (manual) or Web of Science database.
4. For CSSCI: check 南京大学评价中心最新目录 (manual).
5. Classify each journal: SSCI / A&HCI / Scopus Q1/Q2 / CSSCI / 北大核心 / 需核验.

## Output

Table of journals with index status. Mark unverifiable journals as 「需核验」.
