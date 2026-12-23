# UPSC Prelims PYQ Subject Weightage & Era Trends Dataset (1979–2026)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25556649.svg)](https://doi.org/10.5281/zenodo.25556649)
[![Interactive Report](https://img.shields.io/badge/Interactive_Report-pyqhelix.com-18335C)](https://pyqhelix.com/analysis/subject-weightage)
[![Kaggle Dataset](https://img.shields.io/badge/Kaggle-Dataset-20BEFF?logo=kaggle&logoColor=white)](https://www.kaggle.com/datasets/sampathmannam/upsc-prelims-pyq-weightage-1979-2026)
[![Hindi Archive](https://img.shields.io/badge/Hindi_PYQs-8%2C925_Solved-0F766E)](https://pyqhelix.com/hi)

Open-access empirical dataset covering **8,925 verified UPSC Prelims Previous Year Questions** across Civil Services (**CSE**: 5,505 questions, 1979–2026), **CDS**, **CAPF**, and **ESE**, published by **[PYQ Helix](https://pyqhelix.com/)**.

![UPSC Prelims Subject Weightage 1979–2026](./charts/upsc-prelims-subject-weightage-1979-2026.svg)

## Interactive Archives & Verification Sources
- **Full Interactive Weightage & Format Report:** [https://pyqhelix.com/analysis/subject-weightage](https://pyqhelix.com/analysis/subject-weightage)
- **Browse All 8,925 Verified PYQs (English, No Login):** [https://pyqhelix.com/pyq](https://pyqhelix.com/pyq)
- **UPSC प्रारंभिक PYQ हिंदी संग्रह (8,925 Solved Questions in Hindi):** [https://pyqhelix.com/hi](https://pyqhelix.com/hi)
- **UPSC CSE 2026 Solved Paper & Mock:** [https://pyqhelix.com/pyq/cse/2026](https://pyqhelix.com/pyq/cse/2026) · [हिंदी में](https://pyqhelix.com/hi/pyq/cse/2026)
- **Cross-Exam Precedent Radar (CDS/CAPF/ESE → CSE):** [https://pyqhelix.com/cross-exam](https://pyqhelix.com/cross-exam)
- **Kaggle Dataset Mirror:** [https://www.kaggle.com/datasets/sampathmannam/upsc-prelims-pyq-weightage-1979-2026](https://www.kaggle.com/datasets/sampathmannam/upsc-prelims-pyq-weightage-1979-2026)
- **Zenodo Permanent Archive (DOI):** [https://doi.org/10.5281/zenodo.25556649](https://doi.org/10.5281/zenodo.25556649) (`v1.2.0`: [https://zenodo.org/records/25556650](https://zenodo.org/records/25556650))

---

## Files Included

| Path | Description |
| :--- | :--- |
| `data/upsc-prelims-subject-weightage-1979-2026.csv` | Tidy per-exam, per-year, per-subject question counts, paper totals, and percentage share (`exam,year,subject,question_count,paper_total,share_pct`). |
| `data/upsc-prelims-subject-weightage-1979-2026.json` | Structured JSON containing overall counts, CSE era shifts (`1979–2012`, `2013–2019`, `2020–2026`), question-format shifts, and the 48-year CSE matrix. |
| `charts/upsc-prelims-subject-weightage-1979-2026.svg` | High-resolution vector summary chart (CC BY 4.0, free to embed in blogs, videos, and study notes). |
| `notebooks/analyze_upsc_pyq_trends.py` | Zero-dependency Python script to reproduce summary tables and check subject trends locally. |

---

## CSE Prelims Subject Weightage Across Eras (1979–2026)

| Subject | Total CSE (1979–2026) | Early (1979–2012) | Mid (2013–2019) | Modern (2020–2026) |
| :--- | ---: | ---: | ---: | ---: |
| Indian Economy | 790 | 468 (11%) | 171 (24%) | **151 (22%)** |
| Polity & Governance | 601 | 397 (10%) | 95 (14%) | **109 (16%)** |
| Geography & Mapping | 943 | 759 (18%) | 85 (12%) | **99 (14%)** |
| Science & Technology | 1,118 | 954 (23%) | 84 (12%) | **80 (11%)** |
| Environment & Ecology | 305 | 133 (3%) | 101 (14%) | **71 (10%)** |
| Ancient & Medieval History | 390 | 302 (7%) | 36 (5%) | **52 (7%)** |
| General Studies | 419 | 348 (8%) | 26 (4%) | **45 (6%)** |
| Modern Indian History | 592 | 499 (12%) | 52 (7%) | **41 (6%)** |
| IR & Global Mapping | 167 | 116 (3%) | 23 (3%) | **28 (4%)** |
| Art & Culture | 180 | 129 (3%) | 27 (4%) | **24 (3%)** |

## CSE Question Format Shifts (2013–2019 vs. 2020–2026)

| Question Format | 2013–2019 Share | 2020–2026 Share |
| :--- | ---: | ---: |
| Single Statement Direct MCQ | 0% (0) | **0% (0)** |
| Multi-Statement Code (1 & 2 only) | 48% (337) | **48% (336)** |
| Count Logic (How many correct?) | 3% (19) | **13% (94)** |
| Statement-I & Statement-II Causal | 0% (0) | **6% (45)** |
| Pair-Matching Table | 5% (34) | **4% (26)** |

## CSE Prelims Year-by-Year Subject Matrix (2015–2026)

| Year | Total | Economy | Polity | Geography | History + Art | Environment | Sci & Tech | IR & GS |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026](https://pyqhelix.com/pyq/cse/2026) | 100 | 19 | 12 | 9 | 21 | 10 | 14 | 15 |
| [2025](https://pyqhelix.com/pyq/cse/2025) | 100 | 19 | 19 | 14 | 16 | 12 | 12 | 8 |
| [2024](https://pyqhelix.com/pyq/cse/2024) | 100 | 22 | 17 | 20 | 11 | 6 | 11 | 13 |
| [2023](https://pyqhelix.com/pyq/cse/2023) | 100 | 24 | 15 | 18 | 13 | 6 | 5 | 19 |
| [2022](https://pyqhelix.com/pyq/cse/2022) | 100 | 23 | 10 | 12 | 16 | 12 | 14 | 13 |
| [2021](https://pyqhelix.com/pyq/cse/2021) | 100 | 16 | 18 | 13 | 21 | 18 | 10 | 4 |
| [2020](https://pyqhelix.com/pyq/cse/2020) | 100 | 28 | 18 | 13 | 19 | 7 | 14 | 1 |
| [2019](https://pyqhelix.com/pyq/cse/2019) | 100 | 27 | 12 | 10 | 15 | 14 | 14 | 8 |
| [2018](https://pyqhelix.com/pyq/cse/2018) | 100 | 27 | 13 | 10 | 22 | 8 | 15 | 5 |
| [2017](https://pyqhelix.com/pyq/cse/2017) | 100 | 28 | 22 | 7 | 14 | 14 | 7 | 8 |
| [2016](https://pyqhelix.com/pyq/cse/2016) | 100 | 38 | 5 | 4 | 17 | 18 | 11 | 7 |
| [2015](https://pyqhelix.com/pyq/cse/2015) | 100 | 21 | 14 | 16 | 15 | 15 | 8 | 11 |

---

## Quickstart (Python)

```bash
python3 notebooks/analyze_upsc_pyq_trends.py
```

Or load directly with pandas:

```python
import pandas as pd

df = pd.read_csv("data/upsc-prelims-subject-weightage-1979-2026.csv")
cse_modern = df[(df["exam"] == "CSE") & (df["year"] >= 2020)]
print(cse_modern.groupby("subject")["question_count"].sum().sort_values(ascending=False))
```

## Citation & License

Licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)**. You are free to share, chart, remix, and publish analyses using this dataset with attribution:

> PYQ Helix. (2026). *UPSC Prelims Subject-Wise PYQ Weightage & Era Trends Dataset (1979–2026)* (Version v1.2.0). Zenodo. https://doi.org/10.5281/zenodo.25556649 · Interactive report: https://pyqhelix.com/analysis/subject-weightage
