# Research Workflow

## Marker Grouping

Group markers first, then research within each group. This reduces duplicated searches and makes source trails consistent.

| Group | Common Markers | Source Bias |
| --- | --- | --- |
| Systemic autoimmune rheumatic disease | ANA, dsDNA, Sm, SSA/Ro, Ro52, SSB, Scl-70, Jo-1, ribosomal P, RNP, histone, centromere, nucleosome, PM-Scl | FDA CTD/ANA panels plus ANA subtype performance tables. |
| Rheumatoid arthritis | anti-CCP, RF isotypes, RA33, MCV, MMP-3 | FDA RA assays plus RA diagnostic meta-analyses. |
| Antiphospholipid syndrome | anticardiolipin, beta-2 glycoprotein I, domain 1, PS/PT | FDA aPL assays plus APS criteria and non-criteria marker literature. |
| Vasculitis and renal autoimmunity | PR3, MPO, GBM, PLA2R | FDA vasculitis/renal assays plus disease-specific meta-analyses. |
| Autoimmune liver disease | AMA-M2, sp100, gp210, SLA/LP, LKM-1, LC-1, ASMA | FDA autoimmune liver assays plus liver autoantibody reviews. |
| Type 1 diabetes | GADA, IAA, ICA, IA-2A, ZnT8A | FDA/Kronus assays plus diabetes autoantibody standardization literature. |
| Celiac, IBD, autoimmune gastritis | DGP, tTG, ASCA, intrinsic factor, parietal cell | FDA celiac/ASCA/gastritis assays plus disease-specific reviews. |
| Autoimmune blistering disease | BP180, BP230, Dsg1, Dsg3 | FDA dermatology assay summaries; they often include clinical sensitivity/specificity. |

## Write Plan

1. Export or read the current Sheet4 rows.
2. Build a local row matrix with all columns present.
3. Validate the matrix before writing.
4. Write the header expansion and all filled cells as one coherent update.
5. Read back a narrow verification range:
   - header row
   - first 3 marker rows
   - last 3 marker rows
   - added helper columns

## Performance Notes

Use this shape:

`Disease: sensitivity X%, specificity Y% (source/assay); limitation.`

Examples:

- `SLE: ANA sensitivity 93%, specificity 57%; screening marker, not specific.`
- `Primary membranous nephropathy: ELISA sensitivity 66.9%, specificity 99.6% in FDA summary.`
- `RA activity/prognosis: not a stand-alone diagnostic marker; correlates with synovitis/inflammation.`
