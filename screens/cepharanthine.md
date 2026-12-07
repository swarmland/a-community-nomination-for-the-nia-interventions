# Cepharanthine preliminary reserve screen

**Status as of 7 December 2026: reserve, zero completed-dossier credit.** The parent compound is PubChem CID 10206, CAS 481-49-2. The animal survival report needs cohort-specific verification before it can support prioritization. [Compound identity and aliases](https://pubchem.ncbi.nlm.nih.gov/compound/10206) · [Fan et al., PMID 42966158](https://pubmed.ncbi.nlm.nih.gov/42966158/)

## Mouse survival report

Fan et al. identify naturally aged mice and a Hutchinson–Gilford progeria syndrome (HGPS) mouse model as separate parts of their study, alongside zebrafish and *C. elegans*. The abstract describes survival analysis and groups all four models in a sentence reporting several benefits, including longer lifespan. The abstract does not give a cohort-specific survival estimate, significance result or time origin for either mouse model. Full cohort-level methods and figures were unavailable in this review. [Author abstract, DOI 10.1016/j.phymed.2026.158875](https://doi.org/10.1016/j.phymed.2026.158875)

For each mouse cohort, verify strain or genotype, sex, starting age, counts by arm, study material, vehicle, dose and route, treatment duration, follow-up cutoff and event and censoring rules against the original methods and figures. Obtain the survival curves and, if available, the event data before estimating any change in median lifespan. Keep progeria and naturally aged mouse outcomes separate when evaluating relevance to UM-HET3 testing. [Fan et al., PMID 42966158](https://pubmed.ncbi.nlm.nih.gov/42966158/)

## Measured single-dose rat exposure

Deng et al. randomized 12 male Sprague–Dawley rats (220–250 g) after a 12-hour fast, six per route. They used cepharanthine reported at greater than 98% purity. One group received 10 mg/kg by gavage in saline containing 0.5% methylcellulose. The other received 1 mg/kg in saline by tail-vein injection. Serial sampling extended through 48 hours. LC–MS/MS measured parent cepharanthine in plasma, with a lower limit of quantification of 0.1 ng/mL. [Deng et al., Methods and Table 3, PMID 28521597](https://pmc.ncbi.nlm.nih.gov/articles/PMC6130670/)

| Table 3 measure, mean ± SD | Oral gavage | Intravenous injection |
| --- | ---: | ---: |
| Peak plasma concentration (ng/mL) | 46.89 ± 5.25 | 153.7 ± 16.18 |
| Time to peak (h) | 2.67 ± 1.16 | Not reported |
| Terminal half-life (h) | 11.02 ± 1.32 | 6.76 ± 1.21 |
| AUC to the last time point (ng·h/mL) | 406.63 ± 62.57 | 717.81 ± 158.35 |
| AUC extrapolated to infinity (ng·h/mL) | 422.26 ± 66.91 | 721.80 ± 160.76 |

The Results text prints the intravenous peak as 153.17 ± 16.18 ng/mL, compared with 153.7 ± 16.18 ng/mL in Table 3. The authors report **5.65 ± 0.35% absolute oral bioavailability**. As a check on scale, the ratio of the dose-normalized group mean AUCs to the last time point is `100 × (406.63 / 10) / (717.81 / 1) ≈ 5.66%`. This calculation uses group means and yields no estimate of variability. The rat experiment measures exposure after a single dose of the stated formulation and is insufficient to estimate aged mouse exposure from pellets. [Deng et al., Results and Table 3, DOI 10.1080/13880209.2017.1328446](https://doi.org/10.1080/13880209.2017.1328446)

## ITP overlap and next evidence

The 13 April 2026 NIA roster snapshot, checked on 7 December 2026, has 118 rows through C2025. The normalized names and CAS below each returned zero rows. Acarbose returned six, including a combination. This check covers those rows and leaves later selections and prior pilots open. [NIA cohort table](https://www.nia.nih.gov/es/node/45) · [Scope and controls](../checks/itp-eligibility.md)

```sh
python3 checks/search-cohort-table.py roster.tsv cepharanthine cepharanthin \
  cepharantin 'O-methylcepharanoline' '481-49-2' acarbose
```

Keep this entry at zero credit while verifying the original survival protocol and event evidence, prior and current ITP status, and repeat-dose tolerability at measured exposure in both sexes. A dietary assessment also needs ingredient and lot identity, finished-pellet assay results including recovery and storage retention, intake and achieved exposure, and a second distinct reviewer.
