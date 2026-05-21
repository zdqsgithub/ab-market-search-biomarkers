# AB Market Search Biomarkers

Codex skill for filling autoimmune biomarker market-research spreadsheets, with the current workflow focused on Sheet4 of:

`https://docs.google.com/spreadsheets/d/1-fgOfxIyWxAirwmfuphvBUG31kVyW54ytvLUNW4yeFg/edit?gid=1378974476#gid=1378974476`

The skill standardizes marker research across:

- Disease association
- FDA-cleared autoimmune antibody test device evidence
- FDA decision-summary links
- Available treatment options
- Whether the diagnostic biomarker is also the treatment biomarker
- Research timestamp
- Sources
- Sensitivity/specificity notes

Run the matrix validator against any Sheet4 CSV export before writing back to the live sheet:

```powershell
py scripts\validate_sheet4_matrix.py path\to\sheet4.csv
```
