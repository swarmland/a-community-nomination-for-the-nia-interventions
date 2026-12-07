# UM-HET3 survival studies and ITP cohort evidence

**Check on 7 December 2026.** A new preprint reports a survival result for an AZD-8055 and celastrol combination in female UM-HET3 mice. Keep the combination and the separately studied single agents distinct. The evidence below supplies a follow-up lead and no dossier credit.

## December 2026 combination study

The original bioRxiv record dates Mitchell et al. v1 to 2 December 2026. Its abstract describes a one-month dietary RNA-seq screen of 45 interventions, followed by a lifespan experiment involving nine interventions in UM-HET3 mice. It says the lifespan experiment followed the ITP protocol. The abstract gives these outcomes. [Mitchell et al., bioRxiv v1, DOI 10.64898/2026.11.30.770234](https://api.biorxiv.org/details/biorxiv/10.64898/2026.11.30.770234)

| Comparison | Outcome reported in the abstract |
| --- | --- |
| AZD-8055 plus celastrol in females | Median lifespan 10.7% higher and 90th-percentile age 10.5% higher than in controls |
| ML-228, selumetinib plus celastrol, and RO4987655 in females | Higher 90th-percentile age for each intervention than in controls. Separate effect sizes are absent from the abstract. |
| Male lifespan comparisons | No treatment had a statistically significant effect. |

The authors report that control females lived about 70 days less than the female ITP cohort average. This weakens comparisons to historical controls. The accessible record does not give the survival start age, sites, arm sizes, diet concentrations, event data, the full assignment list or the basis of the historical 70-day comparison. The HTML, PDF and source XML were unavailable when checked. The percentages describe the matched comparisons reported in the abstract. Keep the possibility of combination-specific effects open until its individual arms and analyses can be verified. [Original bioRxiv version and abstract](https://api.biorxiv.org/details/biorxiv/10.64898/2026.11.30.770234)

## Earlier single-agent studies

Shindyapina et al. v1 used these separate designs. The full manuscript was made public by a coauthor. [Shindyapina et al., DOI 10.1101/2025.06.26.661776](https://doi.org/10.1101/2025.06.26.661776) · [Author-shared manuscript, Animals Methods and Figures 3–4](https://www.researchgate.net/publication/393338903_Molecular_signatures_of_longevity_identify_compounds_that_extend_mouse_lifespan_and_healthspan)

| Design | Source details and outcome |
| --- | --- |
| One-month UM-HET3 expression screen | Mice age three months, bred at Michigan. The Methods list AZD-8055 at 20 ppm, celastrol at 8 ppm and rilmenidine at 10 ppm among separate diets. The endpoints were liver and kidney sampling. This was a short-term expression study. |
| Late-start C57BL/6JN single agents | Mice obtained at 24–25 months; treated groups of 20–24, with 44 untreated controls (21 males and 23 females). Figure 3 gives survival comparisons at 20 ppm AZD-8055, 8 ppm celastrol, 100 ppm selumetinib and 600 ppm LY-294002. The Results report longer median survival with these agents; AZD-8055 and LY-294002 effects were male-specific, while celastrol and selumetinib trended across sexes with limited power for separate tests. |
| Six-month-start UM-HET3 single agents | Three separate TestDiet 5053 chow arms contained 100 ppm selumetinib, 1,000 ppm vorinostat or 50 ppm GDC-0941 (pictilisib), compared with 5053 controls. The Results report longer survival in males for selumetinib and vorinostat and no benefit with GDC-0941. The Methods report following mice to death or moribund state and exclude mice killed at scheduled healthspan assessments from the survival curve. |

The two preprints include overlapping investigators. Their reported treatment groups and endpoints have to be matched independently. Concentrations in the 2025 mouse diets cannot establish the amounts in the later combination. The single-agent results do not establish an effect for the combination or a contribution by either component under the later design.

## Dated ITP cohort queries

Run `python3 checks/search-cohort-table.py roster.tsv` with the quoted terms below against the dated 118-row NIA snapshot, covering 2004–2025. Each listed term in the first eight rows returned zero matches. [NIA cohort table](https://www.nia.nih.gov/es/node/45) · [Snapshot and retrieval limits](itp-eligibility.md)

| Intervention | Terms checked | Matches |
| --- | --- | ---: |
| AZD-8055 | `AZD8055`, `AZD-8055`, `AZD 8055`, `1009298-09-2` [PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/25262965) | 0 |
| Celastrol | `celastrol`, `tripterin`, `34157-83-0` [PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/122724) | 0 |
| Selumetinib | `selumetinib`, `AZD6244`, `Koselugo` [NCI](https://www.cancer.gov/publications/dictionaries/cancer-terms/def/selumetinib-sulfate) | 0 |
| ML-228 | `ML-228`, `ML228`, `ML 228`, `1357171-62-0` [PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/46742353) | 0 |
| RO4987655 | `RO4987655`, `CH4987655` [Primary identity, PMID 22767668](https://pubmed.ncbi.nlm.nih.gov/22767668/) | 0 |
| Vorinostat | `vorinostat`, `SAHA`, `Zolinza` [NCI SEER](https://seer.cancer.gov/seertools/seerrx/rx/53c44b01102c1290262dc89a/) | 0 |
| Pictilisib | `GDC-0941`, `pictilisib` [Primary identity, PMID 27565810](https://pubmed.ncbi.nlm.nih.gov/27565810/) | 0 |
| LY-294002 | `LY294002`, `LY-294002`, `154447-36-6` [NLM MeSH](https://meshb.nlm.nih.gov/record/ui?ui=C085911) | 0 |
| Positive controls | `forskolin` and `rapamycin` | 1 and 11 |

NIA describes the ITP as a collaboration across Jackson Laboratory, the University of Michigan and UT Health San Antonio. Use of the ITP protocol and mouse stock establishes a methodological link. Formal selection, dosing and pilot status require their own dated evidence. The abstract and the bounded name search leave those questions open for the named candidate arms. [NIA ITP overview](https://www.nia.nih.gov/research/dab/interventions-testing-program-itp/)
