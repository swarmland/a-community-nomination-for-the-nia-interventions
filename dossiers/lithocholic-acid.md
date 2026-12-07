# Lithocholic acid · candidate under review

**Decision on 6 December 2026.** Give this candidate lower priority for nomination on the strength of mouse survival evidence. Qu and colleagues observed higher median survival in all six sex-by-cohort comparisons after treatment began at one year of age. They judged the evidence for a mouse lifespan benefit inconclusive.

## Independent worm comparison

In Sirakawin et al.’s 6-cm dish screen, the bile-acid batch had a restricted mean lifespan of 14.13 days in 52 lithocholic-acid-treated worms and 14.12 days in 115 concurrent controls. The reported comparison gave P = 0.9716. The observed difference was 0.01 day using the rounded means. This provides a specific experimental setting in which the investigators detected no survival benefit. It does not establish equivalence. The workbook also provides plate-level survival counts. [Primary study, Figure 1b](https://doi.org/10.1111/acel.14064) · [Supplementary tables, batch 6, rows 41 and 45](https://pmc-oa-opendata.s3.amazonaws.com/PMC10928581.1/ACEL-23-e14064-s001.xlsx)

I independently reconstructed the batch 6 log-rank comparison from the 6-cm raw-count worksheet. Rows 137–139 contain three treated plates and rows 152–155 contain four control plates. The counts reconcile to 37 deaths and 15 censored observations among 52 treated worms, and 80 deaths and 35 censored observations among 115 controls. At each observation day I used the pre-observation risk sets and removed censored worms after accounting for that day's deaths. The sum of observed minus expected deaths in the treated group was −0.139884, with summed hypergeometric variance 15.446153. The two-sided log-rank P was 0.971607, reproducing the reported 0.9716. This reproduces the authors’ pooled worm analysis. It does not test a plate-level treatment effect or speak to mouse survival. [Original workbook, batch 6 raw counts](https://pmc-oa-opendata.s3.amazonaws.com/PMC10928581.1/ACEL-23-e14064-s001.xlsx)

To reproduce the calculation, download the linked workbook and run `python3 checks/lithocholic-worm-survival.py ACEL-23-e14064-s001.xlsx` from the repository root. The script prints the daily risk sets, deaths and censored counts, and checks them against the published number alive on each day. [Verification script](../checks/lithocholic-worm-survival.py)

## Mouse survival evidence

| Cohort | Initially allocated, both sexes | Removed during follow-up | Male change reported in main text | Female change reported in main text |
| --- | ---: | ---: | ---: | ---: |
| 1 | 679 | 37 | +5.1% | +10.3% |
| 2 | 687 | 56 | +9.6% | +8.3% |
| 3 | 622 | 33 | +9.4% | +12.5% |

The paper reports five survival comparisons with P > 0.05. The exception was cohort 2 females (P = 0.0466). These percentages describe changes in medians, whereas the reported P values pertain to survival comparisons. Selecting the one nominally significant comparison would overstate the evidence. The Methods describe the removals as censored and excluded from the lifespan calculation. They also report animals still alive at study closure, so initial counts minus removals are not event counts. [Figure 4g, Methods and Supplementary Table 4](https://doi.org/10.1038/s41586-024-08329-5)

The public peer-review file clarifies the follow-up status. In their response on pp. 27–28 the authors described the mouse curves as partial at that revision. On p. 32 they said they intended to continue observation at least until all controls had died. That statement records planned follow-up. The published data-availability section identifies IPX0007019000 as a proteomics deposit for cell validation. It does not identify an archive of final mouse survival times. A reviewer would need dated event or censoring records by treatment, sex and cohort to refit the curves. [Peer-review file](https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-024-08329-5/MediaObjects/41586_2024_8329_MOESM3_ESM.pdf) · [Data availability](https://www.nature.com/articles/s41586-024-08329-5#data-availability)

### Reconciling allocation with the survival analysis

Adding the four sex-by-treatment rows per cohort in Supplementary Table 4 gives the counts below. Across cohorts, 1,988 animals were initially allocated and 126 were removed. The remaining 1,862 equal the sum of deaths and censored observations in the published analysis. The animals removed before this accounting are distinct from the censored observations counted in the table. These totals reconcile the denominators but cannot reconstruct individual event times. [Supplementary Table 4, Figure 4g rows and footnotes c–e](https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-024-08329-5/MediaObjects/41586_2024_8329_MOESM7_ESM.pdf)

| Cohort | Death events | Censored in Table 4 | Total analyzed |
| --- | ---: | ---: | ---: |
| 1 | 614 | 28 | 642 |
| 2 | 605 | 26 | 631 |
| 3 | 508 | 81 | 589 |

### What denominator produces the reported percentages?

Supplementary Table 4 reports median lifespan as age in days. Calculating the percentage change in median age from these values gives smaller numbers than the main text. Starting the clock at treatment instead answers a different question. The last column below illustrates remaining median life using 365 days as the assumed start. That is a sensitivity calculation; the exact treatment day for each animal was unavailable in these files.

| Cohort and sex | Vehicle median age (days) | LCA median age (days) | Gain (days) | Gain / vehicle median age | Gain / (vehicle median age − 365) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 male | 779 | 800 | 21 | 2.70% | 5.07% |
| 1 female | 750 | 793 | 43 | 5.73% | 11.17% |
| 2 male | 800 | 842 | 42 | 5.25% | 9.66% |
| 2 female | 786 | 821 | 35 | 4.45% | 8.31% |
| 3 male | 790 | 830 | 40 | 5.06% | 9.41% |
| 3 female | 765 | 815 | 50 | 6.54% | 12.50% |

Using remaining life closely approximates five of the six percentages in the main text. For cohort 1 females, neither calculation reproduces the stated 10.3%. Use the absolute medians when comparing compounds until that discrepancy is reconciled. The supplementary PDF includes death and censor counts but supplies summary rows. The linked Figure 4 workbook contains sheets for panels 4c and 4f, so it cannot supply the individual event times for panel 4g. These calculations check the reported summaries; they do not independently refit the survival curves. [Supplementary Table 4, Figure 4g rows](https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-024-08329-5/MediaObjects/41586_2024_8329_MOESM7_ESM.pdf) · [Figure 4 source workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-024-08329-5/MediaObjects/41586_2024_8329_MOESM10_ESM.xlsx)

The January 2025 correction replaced a duplicated histology image in Extended Data Figure 7j and added source data. Its scope was the muscle images. [Publisher correction](https://doi.org/10.1038/s41586-025-08693-w)

## Exposure and eligibility

The paper includes a separate month-long experiment measuring serum and muscle exposure in aged mice after oral administration in drinking water. The functional and molecular outcomes are separate endpoints from survival. Long-term feed stability, achieved dietary exposure, safety at that exposure, and current supplier specifications and cost remain to be verified for a chow nomination. [Primary study](https://doi.org/10.1038/s41586-024-08329-5)

Fickert et al. documented acute liver and bile-duct injury in Swiss albino mice eating feed supplemented with 1% lithocholic acid. Figures 1 and 2 show liver infarcts and cholangitis. The authors report that a 0.5% pilot diet did not reproduce the same cholestatic phenotype. That pilot observation cannot establish a chronic no-observed-adverse-effect level. This safety evidence makes the intended dietary exposure and its relation to the drinking-water survival experiment material to any nomination decision. [Primary feeding study, Figures 1–2, PMID 16436656](https://pubmed.ncbi.nlm.nih.gov/16436656/)

Song et al. randomized young male C57BL/6 mice to ground Teklad 8604 diets, with five mice per group. The lithocholic acid diets contained 0.01%, 0.03%, 0.1%, 0.3% or 1.0% by mass. Feed was replaced daily for seven days. All five mice survived at each concentration through 0.3%, and all five died at 1.0%. The lowest tested concentration with significantly higher serum ALT than control was 0.03%, equivalent to 300 mg/kg diet (P < 0.05). Liver LC–MS/MS found significantly higher parent lithocholic acid at 0.1% and 0.3%. The liver signal appeared below the concentration that caused deaths in this experiment. The dose response is specific to seven days of ground diet in young males. It leaves long-term tolerance, achieved intake and retention in the proposed finished chow open. [Song et al., Methods, Table 1 and Figures 2 and 5, PMID 21747115](https://doi.org/10.1093/toxsci/kfr177)

Bell et al. compared 8–10-week-old female FVB wild-type and *Abcb4*-heterozygous mice fed LabDiet 5002 supplemented with nominal 0.3% lithocholic acid (Sigma L6250, equivalent to 3,000 mg/kg feed on a mass basis). At four weeks, wild-type and heterozygote serum alkaline phosphatase (ALP) means were 108.5 ± 13.6 and 205.7 ± 42.7 U/L, respectively. Total serum bile acids were 12.9 ± 5.3 and 19.0 ± 3.5 µmol/L (means ± SEM). The authors reported no significant difference between genotypes on the supplemented diet for either endpoint. Figure 1C lists N = 10 at four weeks and repeats the earlier week label, leaving the earlier timing unclear. [Bell et al., Methods §§2.1–2.2 and 2.6, Results §3.1 and Figure 1C](https://doi.org/10.1002/lci2.70040)

The reported between-genotype comparison leaves the size of any effect versus unsupplemented chow uncertain. The ALT, AST and fibrosis findings in Figures 1D and 2 come from a separate diet containing 15% fat, 1.25% cholesterol and 0.5% cholic acid (Research Diets D12336). Total serum bile acids do not resolve the concentration of parent lithocholic acid. Measured dietary intake, retained feed concentration, parent exposure and chronic tolerability for the lithocholic acid diet remain open. [Bell et al., Methods §2.1 and Results §§3.1–3.3](https://doi.org/10.1002/lci2.70040)

Ou et al. treated one-year-old mice for a month with 1 g/L lithocholic acid in drinking water formulated with 2-hydroxypropyl-β-cyclodextrin. The study detected no difference in serum ALT or AST with four mice per group and reported no injury in the examined liver sections. This bounds the liver observations to a month and the measured endpoints. The approximately 1 µmol/L serum concentration in Figure 1 comes from a separate high-fat-fed obese mouse cohort receiving the same nominal water concentration. Exposure in the aged liver-safety cohort remains to be established directly. [Ou et al., Figures 1A and 2E–I, PMID 42769983](https://doi.org/10.1093/lifemeta/loag023)

In separate obese animals, gavage with phospholipid-coated lithocholic acid in fish oil produced serum levels near 1 µmol/L in mice at 30 mg/kg. The body-surface-area conversion led to 9.6 mg/kg in macaques, where serum concentration exceeded 6 µmol/L at 30 minutes. At that macaque dose, twice-daily gavage for a week increased serum ALT and AST. In a 13-week obese-macaque comparison, the investigators reported no detected ALT or AST toxicity signal at 0.25 or 0.5 mg/kg per gavage twice daily. Those findings show that matching nominal doses by body surface area can miss large exposure differences. Long-term mouse chow tolerability still requires a finished-feed assay, dietary intake and exposure measurements, and a liver-safety comparison at the intended dietary exposure. [Ou et al., Figures 3B–G and 4K](https://doi.org/10.1093/lifemeta/loag023)

The National Cancer Institute's subchronic dose-ranging study put lithocholic acid in basal feed at 6,800, 10,000, 14,700, 21,600 or 31,500 ppm for one week. The investigators reported instability in that feed and switched to gavage in week 2. Gavage continued three days per week for seven weeks, followed by one week of observation. In the mouse groups that switched to gavage doses of 464 and 681 mg/kg body weight per administration, 4/5 and 2/5 males and 5/5 and 4/5 females survived, respectively. At 1,000, 1,470 and 2,150 mg/kg, survival was 0/5 in each sex at each dose. All five control mice of each sex survived. These outcomes reflect the combined feed and gavage schedule. The report gives the reason for the switch and no quantitative chow retention result. [NCI TR-175, section II.F, printed pp. 9–10, PMID 12799688](https://ntp.niehs.nih.gov/sites/default/files/ntp/htdocs/lt_rpts/tr175.pdf#page=23)

In the separate chronic bioassay, approximately six-week-old B6C3F1 mice received 125 or 250 mg/kg body weight per gavage in freshly prepared corn oil three days per week for 103 weeks, followed by two weeks of observation. Each dose group began with 50 mice per sex and the control groups with 20 per sex. At 105 weeks, the control, low-dose and high-dose groups had 15/20, 37/50 and 32/50 male survivors and 13/20, 34/50 and 41/50 female survivors, respectively. The reported survival tests found no significant positive association between dose and mortality in either sex. Dosed females had slightly lower mean body weight after week 45. The regimen differs from both the aged drinking-water study and the proposed diet. Finished-feed retention, intake, exposure and tolerability still need measurements in the intended chow regimen. [NCI TR-175, sections II.B, II.G and IV.A–B and Table 2](https://ntp.niehs.nih.gov/sites/default/files/ntp/htdocs/lt_rpts/tr175.pdf) · [Report abstract, PMID 12799688](https://pubmed.ncbi.nlm.nih.gov/12799688/)

A search on 6 December 2026 of indexed NIA cohort rows through 2025 for “lithochol” and whole-word “LCA” returned no match. Ursodeoxycholic acid, a different bile acid, appeared in the 2011 cohort. Searches of the displayed ITP data portal and JAX publication index for “lithochol” returned no match. Coverage of more recent selections remains unresolved. [NIA cohort table](https://www.nia.nih.gov/es/node/45) · [ITP data portal](https://phenome.jax.org/projects/ITP1) · [JAX publications](https://mouseion.jax.org/itp_pubs/)

**Reviewer checks.** Compare all six medians and the exclusions to the primary study, verify current ITP selections, and assess whether another mouse survival study would resolve a meaningful uncertainty. Two distinct reviewer sign-offs remain pending.
