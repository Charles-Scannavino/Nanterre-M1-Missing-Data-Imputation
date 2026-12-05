# Architecture and reproduction guide

The original mini-project investigates missing **department affiliation** in teaching records, using course information and other features. This is categorical classification followed by imputation, rather than generic numerical missing-value filling.

| Layer | Location | Role |
|---|---|---|
| Final input | `Version_final/dataE.csv` | Archived teaching records |
| Historical algorithm | `Version_final/imputation.py` | Correlation and KNN approaches, aggregation and CSV export |
| Historical outputs | `Version_final/dataE_Correlation.csv`, `Version_final/dataE_KNN.csv` | Archived results |
| Exploratory code | Root Python scripts and mini-tests | Earlier experiments and utility functions |
| Documentation | `Projet_Python.pages` | Original supporting document |
| Maintenance | `requirements.txt`, `scripts/run_imputation.py` | Portable, non-overwriting execution wrapper |

Input -> missing-department detection -> word/dept correlation or KNN classification -> majority vote per intervenant -> update DPT and LIB_DPT -> two output CSVs.

## Quick start (from the repository root)

Use an isolated Python environment and install the listed dependencies:

```sh
python -m pip install -r requirements.txt
python scripts/run_imputation.py --output-dir ../imputation-run-01
```

The output directory must not already exist. The wrapper prepares a temporary copy with the two legacy absolute input paths substituted, runs it in the new output directory, and checks that both expected CSVs were created. It does not modify the source or archived results. The historical script may still fail on modern dependency versions or unexpected data; the wrapper does not certify the algorithm. Use `--input` for a compatible local CSV. By default verbose historical diagnostics are suppressed; do not share individual-level outputs or logs without checking privacy and redistribution rights.

## Code audit

- The correlation method builds word-count profiles for four departments and votes per intervenant; the KNN section uses `KNeighborsClassifier(n_neighbors=45)`.
- The KNN implementation fits independent LabelEncoders to known and unknown observations. This can assign inconsistent numeric representations. A future corrected implementation should use a single fitted preprocessing pipeline (including explicit unknown-category handling and appropriate scaling).
- The unknown-department subset is a prediction set, not a labelled test set; no unbiased accuracy can be inferred from it. Future validation should mask known department labels and separate records by intervenant to reduce leakage.
- Missing-value handling in the export updates only rows with `DPT == 0`, while earlier detection includes blank/NaN values. Confirm intended behavior and preserve already known labels.
- The correlation method can fail for previously unseen tokens or degenerate correlation vectors. Add explicit handling and tests in a future version.
- Historic mini-tests are scripts, not a validated automated test suite. Some refer to data filenames outside the selected archive; retain them as development history.

Future modular implementation: `load/validate -> preprocess -> predict -> aggregate -> export -> evaluate`, with synthetic or appropriately anonymized fixtures. Pin dependencies only after validation. The historical algorithms and CSVs remain intact.
