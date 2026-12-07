# Survival in the 12-ingredient late-life diet study

Brookes et al. allocated male C57BL/6J mice at 18 months using baseline ranks, began the interventions at 20 months and ended follow-up at 30 months. All groups switched to fresh soaked CRM-P food. The dietary group received the 12-ingredient formulation at the reported 0.87% by weight. Both [pterostilbene](../dossiers/pterostilbene.md) and [L-theanine](../dossiers/l-theanine.md) were ingredients. The control and dietary groups received vehicle gavage and injection when the separate senolytic group received its scheduled interventions. The authors report procedure-associated deaths after the first injection course across all groups and give a sensitivity analysis that treats these as censored. [Brookes et al., preprint Methods 2.1–2.2 and Figure 1](https://doi.org/10.20944/preprints202512.2725.v1)

## Verify the event rows

The Figshare deposits labeled Aging Cell and Antioxidants contain the same 38 rows by animal ID in each corresponding pair of survival sheets, with the same arm, chronological age and event code. The labels identify the workbook deposits. The study description and published figure values below are from the preprint. [Later author workbook](https://doi.org/10.6084/m9.figshare.33942307.v1) · [Earlier author workbook](https://doi.org/10.6084/m9.figshare.30987265.v1)

| Analysis and arm | Animals | Events | Censored | First age at or below 50% (days) | Median with plateau midpoint (days) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Main, control | 12 | 12 | 0 | 703 | 708.5 |
| Main, mixture | 13 | 10 | 3 | 830 | 830 |
| Main, senolytic | 13 | 9 | 4 | 834 | 834 |
| Procedure-censored, control | 12 | 8 | 4 | 718 | 719 |
| Procedure-censored, mixture | 13 | 7 | 6 | 857 | 860.5 |
| Procedure-censored, senolytic | 13 | 6 | 7 | 850 | 852 |

Use the first age at or below half survival for one definition. For the other, average the start of a plateau exactly at half survival with the next event age below half. If an event immediately crosses below half, both definitions give that age. In the main control arm, the 50% plateau spans ages 703–714 days. The reported main medians (703, 830 and 834 days) agree with the first definition. The reported sensitivity medians (719, 860.5 and 852 days) agree with the plateau midpoints. The preprint does not explain this difference in matching conventions. [Brookes et al., Results 3.2.1](https://doi.org/10.20944/preprints202512.2725.v1) · [Later workbook, main and procedure-censored sheets](https://doi.org/10.6084/m9.figshare.33942307.v1)

The main sheets code two animals in the senolytic group as censored before treatment and five animals across the two treatment groups as censored at age 896 days. The sensitivity sheets change ten event flags to censorings at ages 628–645 days, comprising four controls, three mixture animals and three senolytic animals. Ages and arm assignments agree across the analyses. Unadjusted two-sided log-rank P values against control are 0.045310 for the mixture and 0.042663 for the senolytic regimen in the main analysis, reproducing Figure 1 to its displayed precision. The corresponding procedure-censored values are 0.044383 and 0.020070. The event flags do not independently establish cause of death. [Brookes et al., Methods 2.2 and Figure 1](https://doi.org/10.20944/preprints202512.2725.v1) · [Earlier workbook, `Fig 1 (b)` and `Sup fig 4`](https://doi.org/10.6084/m9.figshare.30987265.v1)

From the repository root, download the XLSX file from each deposit and run:

```sh
python3 checks/twelve-ingredient-survival.py \
  'Raw data piled Aging Cell Novos Study.xlsx' 'Raw data piled.xlsx'
```

The scheduled cutoff and short-lived contemporaneous controls limit interpretation of late survival. The study supports a survival comparison of the mixture against its control under this feeding and procedure schedule. Its design leaves the contribution of each ingredient, stability and exposure in a finished single-agent diet, and current ITP eligibility open. This verification adds zero completed-dossier credit. [Brookes et al., Results 3.2.1 and Discussion](https://doi.org/10.20944/preprints202512.2725.v1) · [Dossier completion register](../dossier-completion.md)
