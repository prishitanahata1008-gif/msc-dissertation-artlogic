# Customer Value Segmentation Beyond ARR

A UCL MSc Business Analytics dissertation project: a customer value segmentation of a B2B SaaS customer base, developed with **Artlogic** (an art-industry SaaS platform) as an industry case study. The project asks three guiding questions:

1. Which customers are strategically valuable but under-engaged?
2. Are there customers with high growth potential that are currently overlooked?
3. How do decisions differ when using multi-dimensional segmentation versus ARR-only views?

## What's in this repo

This repo contains the analysis notebooks/scripts and output figures only. It is a record of the analysis for a supervisor/examiner to inspect, not a runnable end-to-end pipeline (the raw data isn't included, see below).

- `Stage1_EDA.ipynb`, `Stage1_EDA_complete.py` — Initial exploratory data analysis of the customer and subscription data.
- `Stage2_AnalyticalMethods.ipynb` — Feature engineering and exploration of candidate analytical methods; generates the early EDA figures (ARR distribution, tier/type breakdowns, tenure cohorts, first correlation matrix).
- `Stage3_ModelFitting.ipynb` — First clustering attempt, K=6 driven mostly by ARR and billing features. Kept in the repo for the methodology narrative (why it was rejected as an ARR-proxy rather than a true behavioural segmentation), not as the final answer.
- `Stage4_SegmentAnalysis.ipynb` — The canonical notebook. Sections 1-6 profile the earlier flawed Stage 3 clusters. Section 7 onward is the corrected analysis: an 18-feature, 6-dimension behavioural-only reclustering (final K=6), plus segment profiling, ARR/tier validation, and the churn-cohort analysis.
- `identify_malformed.py` — Utility script for flagging malformed/inconsistent records during data cleaning.
- `figures/` — All publication-ready output figures (300 dpi PNGs) and summary tables referenced in the write-up, generated as code cells inside the notebooks above so they stay reproducible by re-running the source notebook.

## Data

Raw and processed data files (CSVs, tens to hundreds of MB) are **intentionally excluded** from this repository, for two reasons:

- **Confidentiality** — the data contains real (anonymized/hashed) Artlogic customer, subscription, and support-ticket records, not suitable for a public repo.
- **Size** — several source files exceed GitHub's practical file size limits (some 50-250MB).

### Data sources and schema

The core dataset is customer subscription line-level data drawn from Artlogic's finance data warehouse (`FIN_vws.vw_CB_subs_linelevel_v2`), covering subscription activation/cancellation dates, billing cycle, product family, ARR tier, and MRR (local currency and GBP). Customer IDs are one-way hashed (`SHA256` with a salt) before leaving the source system, so no record in this dataset can be traced back to a named customer. Full column-level documentation, including the exact extraction query, is in [`customer_lineleve_metadata.md`](customer_lineleve_metadata.md) (present locally, excluded from this repo as it accompanies the excluded data).

This is joined with support-ticket data (Zendesk exports, tagged and categorised) and a derived churned-customer cohort (2024-2026) to build the full feature set used in Stage 4.

## Notebook pipeline order

Run/read in this order: **Stage 1 → Stage 2 → Stage 3 → Stage 4**. Stage 1 and 2 establish the data and feature groundwork; Stage 3 is a deliberately-superseded first modelling attempt kept for methodological transparency; Stage 4 is where the final segmentation, validation, and findings live.

## Figures

See [`figures/`](figures/) for all output charts and tables (EDA distributions, correlation matrices, cluster validity sweeps, z-scored cluster heatmap, PCA projection, product mix, and cohort/segment findings), each named to indicate which analysis stage produced it.
