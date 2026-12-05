# Missing Data Imputation

Python mini-project exploring missing-value imputation through correlation-based and K-nearest neighbors (KNN) approaches.

## Academic context

| Item | Details |
| --- | --- |
| Author | Charles Scannavino |
| Institution | Université Paris Nanterre |
| Programme | Master 1 — CMI Data Science for Social Sciences (D3S) |
| Course | Advanced Programming (Programmation avancée) |
| Semester | S1, academic year 2024–2025 |
| Project period | November–December 2024 |
| Language | Python |

## Project objective

Missing values can reduce the usability of tabular datasets and affect subsequent statistical analysis and machine learning. This academic project explores two approaches to reconstructing missing entries in a dataset, with intermediate programming experiments and a final submission containing the input data and two imputed outputs.

The repository preserves the original coursework and experimental files as a historical academic project rather than a production-ready imputation library.

## Methods and workflow

The file inventory identifies the following components:

- **Correlation-based imputation:** an approach intended to exploit relationships between variables; the corresponding output is `Version_final/dataE_Correlation.csv`.
- **K-nearest neighbors (KNN) imputation:** an approach intended to use similar observations to estimate missing entries; the corresponding output is `Version_final/dataE_KNN.csv`.
- **Python programming experiments:** successive mini-tests, a separate functions module, a Pandas-oriented experiment and an experiment involving other libraries.

The final deliverables associate the same input dataset with two named output datasets. The exact estimation formulas, distance metric, choice of neighbors, handling of missingness, preprocessing, and validation protocol must be checked in the source code before drawing conclusions about the relative quality of the methods.

## Repository structure

```text
.
├── README.md
├── .gitignore
├── Mini_Projet.py
├── Scannavino_Charles_Fonctions.py
├── Scannavino_Charles_Minitest_1.py
├── Scannavino_Charles_Minitest_2.py
├── Scannavino_Charles_Minitest_3.py
├── Scannavino_Charles_Minitest_4.py
├── Scannavino_Charles_Minitest_Autres_Librairies.py
├── Scannavino_Charles_Minitest_Avec_Pandas.py
├── Projet_Python.pages
└── Version_final/
    ├── imputation.py
    ├── dataE.csv
    ├── dataE_Correlation.csv
    └── dataE_KNN.csv
```

The final Python submission is published as `imputation.py` to avoid exposing a student identifier in the filename. The original code is otherwise preserved. The Pages document is retained as supporting project material. Earlier root-level CSV outputs, the course starter solution, the small `test.py` file, the assignment PDF and generated Python bytecode are not part of this selected publication.

## Data and outputs

| File | Role indicated by the inventory |
| --- | --- |
| [`dataE.csv`](Version_final/dataE.csv) | Input dataset in the final submission |
| [`dataE_Correlation.csv`](Version_final/dataE_Correlation.csv) | Correlation-based imputation output |
| [`dataE_KNN.csv`](Version_final/dataE_KNN.csv) | KNN imputation output |

The final output files were last modified on 4 December 2024 according to the original local inventory. The dataset's provenance, number of observations, variables, missing-value proportions and redistribution terms have not been independently established in this documentation.

## Reproduction

Clone the repository:

```bash
git clone https://github.com/Charles-Scannavino/Nanterre-M1-Missing-Data-Imputation.git
cd Nanterre-M1-Missing-Data-Imputation
```

Python 3 is required. The original inventory includes a CPython 3.10 bytecode artifact (not published), suggesting that Python 3.10 was used at some stage of development. Pandas is referenced by the name of an experimental script. The complete dependency list and supported versions have not yet been verified.

Before running the final script:

1. Inspect `Version_final/imputation.py` and its imports, as well as `Scannavino_Charles_Fonctions.py` if referenced.
2. Install the required Python packages in an isolated environment.
3. Check input paths, output paths and any machine-specific settings; work on a copy of the input and existing outputs to avoid overwriting the archived results.
4. Execute the script using its actual entry point and compare the resulting datasets with the archived CSV outputs.

A clean-environment execution has not been performed. The mini-tests are historical experimental scripts, not a verified automated test suite.

## Results and limitations

Two final imputed datasets are preserved for inspection. No quantitative accuracy, runtime, reconstruction error or ranking of the two methods is asserted without reviewing the source and validating the experimental protocol. In particular, a meaningful comparison would require a common evaluation scheme and known reference values for artificially masked observations.

## Credits and usage

Academic coursework by Charles Scannavino, completed at Université Paris Nanterre in 2024. The project is provided for educational and portfolio purposes. No blanket open-source or data license is asserted; third-party materials and datasets remain subject to their respective rights and terms.

## Architecture and portable reproduction

See the [architecture and reproduction guide](docs/ARCHITECTURE.md), [Python dependencies](requirements.txt) and [non-overwriting execution wrapper](scripts/run_imputation.py). The reviewed final script imputes categorical department affiliation and uses KNN classification with 45 neighbors. See the guide for limitations of the original encoding and evaluation. Historical files remain unchanged.
