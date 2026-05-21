# Sheet4 Schema

Sheet4 starts with marker names and is intended to become a compact biomarker research table.

## Existing Columns

| Col | Header | Fill Rule |
| --- | --- | --- |
| A | Marker Name | Preserve the source marker label exactly unless correcting a clear typo requested by the user. |
| B | Disease Name | Specific associated disease or indication; include multiple major diseases only when clinically necessary. |
| C | FDA cleared manufacture for autoimmune antibody test device | FDA-cleared manufacturer/device and clearance identifier, or explicit no-FDA-clearance finding. |
| D | FDA Decision Summary link | Direct FDA PDF, De Novo page, or FDA 510(k) database record. |
| E | Advailable drug for Disease treatment | Concise current treatment options for the disease. Preserve the misspelled header unless the user asks to rename it. |
| F | is the drug biomarker for treatment same as the test device biomarker? | Usually `No`; explain if the marker is diagnostic/prognostic, a treatment-selection biomarker, or a direct drug target. |

## Recommended Added Columns

| Header | Fill Rule |
| --- | --- |
| Research Date/Time | Local research timestamp with timezone, for example `2026-05-21 13:10 PT`. |
| Sources | Direct source URLs separated by ` | `. Include FDA and performance/treatment sources. |
| Sensitivity/Specificity toward disease(s) | Short disease-specific performance summary. Include assay/cutoff dependence and avoid overclaiming. |

## Required Fill Discipline

- Do not leave blanks in columns B through the last added helper column for populated marker rows.
- Use `not found in quick FDA search` rather than leaving FDA fields empty.
- Keep performance notes compact enough to scan in Google Sheets.
- When a marker is a disease-activity or risk marker rather than a diagnostic marker, say so in the performance column.
