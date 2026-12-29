# Valtuma Research 2026: South African loan disclosure and credit data

Open data, methodology and research briefs for three studies published by the Valtuma Editorial Team on [valtuma.co.za](https://valtuma.co.za/research/). Each study is a descriptive audit of public information, with a research snapshot of **24 December 2026** and a publication date of **27 December 2026**. Public dataset version 1.0; disclosure matrix v10.

This repository is a mirror of the published research data. The canonical version of each study is the page on valtuma.co.za linked below.

## Studies

| Code | Study | Sample (brand dataset) | Study page |
|---|---|---|---|
| ZA-1 | Personal Loan Cost Disclosure in South Africa: A 2026 Study of 32 Brands | 32 candidate brands (narrower product cohort: 24) | https://valtuma.co.za/research/personal-loan-cost-disclosure-2026/ |
| ZA-2 | Short-Term Loan Pricing in South Africa: What Calculators Show | 14 candidate short-duration loan brands | https://valtuma.co.za/research/short-term-payday-loan-pricing-2026/ |
| ZA-3 | Credit Rejections and Household Borrowing Pressure in South Africa | 32 candidate brands (narrower product cohort: 24) | https://valtuma.co.za/research/credit-rejection-household-borrowing-pressure-2026/ |

The samples are catalogue-based frames drawn from Valtuma's South African catalogue of personal and short-term loans. They are not probability samples of South African lenders, and brands are not necessarily distinct contracting lenders. Results describe the sample only and are not estimates of market share, legal compliance or lender quality. No study publishes a ranking or a final weighted score.

## ZA-1. Personal loan cost disclosure

Folder: [`personal-loan-cost-disclosure-2026/`](personal-loan-cost-disclosure-2026/)

The audit reviewed public information for 32 loan brands in Valtuma's South African catalogue on 24 December 2026: brand websites, direct lender documents, public price examples and regulatory search results.

Key findings as published:

- 26 of 32 brands (81.25%) met the complete-disclosure test for application documents; six had partial information.
- 6 of 32 brands (18.75%) met the complete test for whether credit life insurance applies and what it costs; 12 had partial information and 14 remained unresolved.
- The difference between these two complete-disclosure rates is 62.5 percentage points. It describes this sample only.
- 8 of 32 brands (25%) met the complete test for the interest rate and its basis; 15 were partial and nine unresolved.
- A repayment total or schedule met the complete test for 14 brands; seven had partial information, ten remained unresolved and one had a documented missing disclosure.
- Across 960 applicable brand-by-subcriterion checks: 440 complete, 373 partial, 144 unresolved and 3 documented missing.
- Two standardised Nedbank calculator scenarios were reconciled to the displayed totals: R10,000 over 12 months, total R14,041.44, difference R4,041.44 (40.41%); and R30,000 over 24 months, total R43,116.96, difference R13,116.96 (43.72%). These are illustrations, not APR figures, guaranteed offers or a price ranking.

## ZA-2. Short-term loan pricing

Folder: [`short-term-payday-loan-pricing-2026/`](short-term-payday-loan-pricing-2026/)

The study combines two separate sets of evidence: National Credit Regulator (NCR) statistics on short-term credit granted, and a December 2026 audit of public information associated with 14 candidate short-duration loan brands.

Key findings as published:

- New short-term credit granted rose from R3.43 billion in Q1 2026 to R3.75 billion in Q2 2026, an increase of 9.26% quarter on quarter using the NCR's underlying figures (NCR Consumer Credit Market Report, Q2 2026, Table 1.5).
- 9 of 14 candidate brands (64.29%) met the complete test for a numerical example or calculator; 9 of 14 also met the test for a total or schedule. These need not be the same nine brands.
- 3 of 14 (21.43%) met the complete test for the interest rate and its basis; 3 of 14 (21.43%) met it for the initiation fee; 2 of 14 (14.29%) met it for the applicability and cost of insurance.
- Six public calculator results were recorded for an input of R1,000 over roughly one month, and three for R3,000 over roughly three months. None was accepted as a verified full cost under the prescribed scenario. A missing verification is not evidence of a hidden charge.

The NCR figures cover a regulatory reporting category and are not amounts lent by the 14 candidate brands.

## ZA-3. Credit rejections and household borrowing pressure

Folder: [`credit-rejection-household-borrowing-pressure-2026/`](credit-rejection-household-borrowing-pressure-2026/)

The study reads official credit statistics from the NCR and the South African Reserve Bank (SARB) alongside an audit of published eligibility and application information for 32 candidate brands.

Key findings as published:

- The NCR credit application rejection rate was 67.73% in Q2 2026, up from 66.21% in Q1 2026, an increase of 1.52 percentage points (NCR Consumer Credit Market Report, Q2 2026, Table 1.4).
- Approximately 20.10 million credit applications were recorded in Q2 2026, down from 20.41 million in Q1 2026. These are applications, not distinct people.
- New credit granted was R165.25 billion in Q2 2026, versus R166.12 billion in Q1 2026.
- SARB reported household debt at 56.5% of nominal disposable income in Q3 2026, compared with 56.6% in Q2 2026; the reported debt-service ratio was 7.7% in Q3 2026.
- In the catalogue audit, 26 of 32 candidates met the complete test for bank account requirements and 26 of 32 for documentation requirements; 8 of 32 met it for income and employment information and 6 of 32 for age and residency requirements.

Rejection rates, application counts and the household debt-to-income ratio have different denominators, periods and populations, and the study draws no causal inference from them.

## Methodology summary

- **Unit of observation.** Each row pairs a catalogue brand with a selected product or product candidate.
- **Evidence.** Brands' own public websites, direct lender documents, public calculators and price examples, and regulatory search results. The catalogue was used to identify brands, not as primary evidence of their terms. No loan applications were submitted and no personalised quotations were obtained.
- **Coding.** Each applicable check is coded D (complete), P (partial), U (unresolved), M (documented missing) or X (not applicable, excluded from the denominator). Unresolved does not mean missing.
- **Rates.** Complete rate = D / (D + P + U + M) × 100. No data are imputed.
- **Unresolved cases.** Where a page or document could not be opened, or a product could not be confidently linked to a legal entity, the observation stayed unresolved rather than being penalised or assumed.
- **Reproduction.** Each study folder contains a `reproduction/` folder with the criterion matrix, aggregate metrics, source register, supplementary tables and a Python 3 script (`reproduce.py`, standard library only) that recomputes the published disclosure counts.

Full criteria, coding rules and field definitions are in each study's `methodology-and-data-dictionary.txt`.

## Repository contents

```
README.md
LICENSE                                   CC BY 4.0 legal code
zenodo_metadata.json                      Metadata for the Zenodo deposit
personal-loan-cost-disclosure-2026/
  data.csv                                Brand dataset, 32 rows
  report.pdf                              Research brief (4 pages)
  methodology-and-data-dictionary.txt     Methodology and data dictionary
  media-kit/                              CREDIT.txt, Summary.txt from the media kit
  charts/                                 Original charts (PNG and SVG)
  reproduction/                           Matrix, metrics, scenarios, sources, reproduce.py
short-term-payday-loan-pricing-2026/
  data.csv                                Brand dataset, 14 rows
  methodology-and-data-dictionary.txt
  media-kit/PRESS.txt
  charts/
  reproduction/                           Includes calculator-observations.csv and NCR series
credit-rejection-household-borrowing-pressure-2026/
  data.csv                                Brand dataset, 32 rows
  methodology-and-data-dictionary.txt
  media-kit/PRESS.txt
  charts/
  reproduction/                           Includes NCR series and official indicators
```

No PDF research brief was published for ZA-2 or ZA-3, so those folders contain no `report.pdf`.

### Main columns in data.csv

- `snapshot_date`: research snapshot date (2026-12-24).
- `candidate_id`, `brand`, `product`: candidate identifier, brand name and selected product.
- `listed_on_valtuma`: whether the brand is listed in the Valtuma catalogue.
- `registry_match_status`, `registry_source_ids`, `product_source_ids`: registry search outcome and source identifiers that link to `reproduction/sources.csv`.
- `product_cohort`: cohort assignment, for example `selected_secondary_cohort` or `scope_hold`.
- Columns ending in `_status`: disclosure code (D, P, U, M or X) for one checklist criterion.
- `license`: CC BY 4.0.

## Licence and attribution

The research data and original Valtuma charts are licensed under the [Creative Commons Attribution 4.0 International licence (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [`LICENSE`](LICENSE). Third-party source material retains its own rights and is not licensed by Valtuma.

Suggested citations:

- Valtuma Editorial Team (2026). *Personal Loan Cost Disclosure in South Africa: A 2026 Study of 32 Brands*. Valtuma Research, 27 December 2026. https://valtuma.co.za/research/personal-loan-cost-disclosure-2026/
- Valtuma Editorial Team (2026). *Short-Term Loan Pricing in South Africa: What Calculators Show*. Valtuma Research. https://valtuma.co.za/research/short-term-payday-loan-pricing-2026/
- Valtuma Editorial Team (2026). *Credit Rejections and Household Borrowing Pressure in South Africa*. Valtuma Research. https://valtuma.co.za/research/credit-rejection-household-borrowing-pressure-2026/

When reusing the data, credit Valtuma, link to the study and the licence, and indicate any changes.

## Commercial disclosure

Valtuma is a commercial loan comparison platform, and the audits begin with its own catalogue. The research was produced by Valtuma's editorial team and is not represented as an independent external expert review. It is not personal financial or legal advice. Valtuma may earn revenue through affiliate partnerships and advertising and may receive a commission when a visitor follows an affiliate link and completes a qualifying action.

## Contact

Media enquiries and corrections: info@valtuma.co.za
