---
name: ab-market-search-biomarkers
description: Use when researching autoimmune or clinical biomarkers for the AB market research Google Sheet, especially filling Sheet4 marker rows with disease associations, FDA-cleared assay manufacturers, FDA decision links, treatment context, source trails, and sensitivity or specificity notes.
---

# AB Market Search Biomarkers

## Purpose

Fill the AB market research biomarker worksheet with source-backed marker research while preserving the live sheet schema and making uncertainty explicit.

Default workbook:

`https://docs.google.com/spreadsheets/d/1-fgOfxIyWxAirwmfuphvBUG31kVyW54ytvLUNW4yeFg/edit`

Default tab for this skill: `Sheet4`.

## Before Editing

1. Read the live Sheet4 headers before every session.
2. Treat row 1 as the schema contract; do not rename existing headers unless the user asks.
3. Use bounded reads and writes. Avoid full-tab dumps after the first orientation.
4. Preserve existing marker names and row order unless the user asks for sorting or restructuring.
5. Add helper columns only after the existing headers. Recommended helper columns:
   - `Research Date/Time`
   - `Sources`
   - `Sensitivity/Specificity toward disease(s)`
6. Because regulatory, clinical-performance, and treatment facts change, verify live sources before writing new claims.
7. Write explicit uncertainty instead of blanks: `not found in quick FDA search`, `not established as stand-alone diagnostic marker`, or `assay/cutoff dependent`.

## Core Workflow

1. Read `references/sheet4-schema.md` for the target column contract.
2. Read `references/source-standards.md` before source collection.
3. Group markers by disease family before searching:
   - systemic autoimmune rheumatic disease markers
   - rheumatoid arthritis markers
   - antiphospholipid syndrome markers
   - vasculitis and renal autoimmunity markers
   - autoimmune liver disease markers
   - type 1 diabetes markers
   - celiac, inflammatory bowel disease, and autoimmune gastritis markers
   - autoimmune blistering disease markers
4. For each marker, fill:
   - disease association
   - one or more FDA-cleared manufacturers/devices, or an explicit no-clearance finding
   - direct FDA 510(k), De Novo, or decision-summary URL when found
   - available disease treatments, with current drug status checked when likely to change
   - whether the treatment biomarker is the same as the diagnostic marker
   - research date/time
   - source URLs
   - concise sensitivity/specificity note with disease and assay limitations
5. Keep cells concise. Use semicolons for multiple items and ` | ` between URLs.
6. Validate the complete row matrix with `scripts/validate_sheet4_matrix.py` before writing.
7. After writing, verify by reading the header, top rows, tail rows, and the newly added helper columns.

## FDA Evidence Rules

- Prefer FDA 510(k), De Novo, PMA, EUA, package insert, or decision-summary pages.
- Use a direct FDA PDF when available, for example `https://www.accessdata.fda.gov/cdrh_docs/pdf13/K130053.pdf`.
- If a PDF is unavailable for an older 510(k), use the FDA 510(k) database record URL, for example `https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K932679`.
- Do not infer FDA clearance from RUO product pages, catalog listings, or laboratory-developed test menus.
- For markers with no defensible FDA-cleared device found, write `No FDA-cleared manufacturer found in quick FDA 510(k)/De Novo search; verify CLIA/LDT/RUO status separately`.

## Performance Evidence Rules

- Sensitivity and specificity must be tied to a disease, assay class, cutoff, or source.
- If metrics vary widely, give a range and state `assay/cutoff dependent`.
- If the marker is prognostic, monitoring, or adjunctive rather than diagnostic, say that plainly.
- Do not present autoantibody positivity as treatment-target equivalence unless the therapy directly targets the same molecule or marker-defined pathway.

## Validation

Run:

```powershell
python scripts/validate_sheet4_matrix.py path\to\sheet4_filled.csv
```

The validator checks required headers, row width, marker preservation, and empty cells in the filled columns.

## References

- `references/sheet4-schema.md`: column contract and fill conventions.
- `references/source-standards.md`: source hierarchy and accepted wording.
- `references/research-workflow.md`: marker grouping and write/verification workflow.
