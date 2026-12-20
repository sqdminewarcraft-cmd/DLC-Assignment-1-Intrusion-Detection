# Binary Network Intrusion Detection Using Deep Learning and Machine Learning

**Deep Learning in Cybersecurity · Astana IT University · Assignment 1**

Student: **Amirlan Abdu (CS 2404)**  
Instructor: Tulenov Beibarys  
2026

[![Open complete notebook in Colab](https://img.shields.io/badge/Colab-Parts_A%E2%80%93D-F9AB00?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/sqdminewarcraft-cmd/DLC-Assignment-1-Intrusion-Detection/blob/main/notebooks/Amirlan_Abdu_DLC_Assignment_1_Parts_ABCD_Clean.ipynb)
[![Report](https://img.shields.io/badge/Report-PDF-1565C0)](report/Amirlan_Abdu_DLC_Assignment_1_Report.pdf)

## 1. Project overview

This project evaluates three supervised classifiers that distinguish benign network flows from malicious flows using the CIC-IDS2017 dataset. A central goal is to measure generalisation under capture-day and attack-type shift rather than randomly mixing traffic from the same captures. All data were supplied for offline analysis; the experiment does not scan or interact with live networks.

The supplied metadata-free Parquet edition contains **2,313,810 flows**, 77 initial numeric predictors and one label. After cleaning, feature screening and duplicate removal, the experiment uses a reproducible **200,000-flow subset** with **65 features**. Capture day and file are used for group-disjoint splitting, not as model inputs.

## 2. Dataset and experimental protocol

| Split | Capture days | Total flows | Benign | Attack | Attack rate |
|---|---|---:|---:|---:|---:|
| Train | Monday, Wednesday, Friday | 140,000 | 110,268 | 29,732 | 21.237% |
| Validation | Tuesday | 30,000 | 29,264 | 736 | 2.453% |
| Test | Thursday | 30,000 | 29,800 | 200 | 0.667% |

The split has zero overlap of capture-day, source-file and original row identifiers. Median imputation and standardisation are fitted only on Train; Validation and Test are transformed using the fitted pipeline. The metadata-free archive does not contain original session IDs or timestamps, so original session-level independence cannot be verified directly.

See [dataset instructions](data/README.md) and the [feature decision audit](results/parts_abc/feature_decisions.csv). The raw archive is not bundled with the repository.

## 3. Assignment breakdown

| Part | Implementation |
|---|---|
| A — Data engineering | Raw quality audit, leakage and feature screening, duplicate removal, group-disjoint split, train-only preprocessing |
| B — Classical models | Balanced Logistic Regression and Random Forest; validation AP hyperparameter selection and CPU profiling |
| C — PyTorch MLP | 65 → 128 → 64 → 1, BatchNorm, ReLU, Dropout, class-weighted BCE, AdamW, early stopping and validation-only threshold selection |
| D — Evaluation | MLP seeds 42, 1024 and 2026, test mean ± SD, synthetic and natural shift, confusion matrices and three concrete error cases |

The notebook calls average precision (AP) `PR_AUC`. Thresholds maximise validation F1 under a 5% FPR ceiling when feasible, with an explicitly flagged maximum-F1 fallback otherwise. There is no Test-based threshold retuning.

## 4. Held-out test results

| Model | PR-AUC (AP) | Recall | Weighted F1 | FPR | Inference (ms / 1,000 flows) |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.019424 | 0.005 | 0.923900 | 0.124866 | 0.402 |
| Random Forest | 0.104109 | 0.005 | 0.979040 | 0.021913 | 33.886 |
| MLP (3 seeds, mean ± SD) | 0.026720 ± 0.001163 | 0.005 ± 0.000 | 0.968502 ± 0.003348 | 0.042427 ± 0.006464 | 0.939 ± 0.016 |

![Test average precision comparison](results/part_d/test_pr_auc.png)

Random Forest ranks attacks best by AP, while Logistic Regression has the lowest CPU inference latency. All five model runs detect only **one of the 200 Test attacks** at their locked operating points. The seemingly high weighted F1 is dominated by benign traffic; the current models are not suitable for operational deployment.

### Distribution shift

The controlled stress test approximately scales timing features by 1.25 and rate features by 0.80 while keeping the same test labels, fitted models and thresholds. This is a feature-space perturbation, not a new physical capture.

![Shift comparison](results/part_d/distribution_shift_comparison.png)

### Error analysis

![Confusion matrices](results/part_d/confusion_matrices.png)

The error analysis examines a previously unseen SQL-injection false negative, a high-volume benign MLP false positive, and a case where the MLP and Random Forest disagree. Read the [case-level evidence](results/part_d/error_cases.csv) and [feature geometry](results/part_d/error_case_feature_geometry.csv).

The [full benchmark table](results/part_d/test_mean_std_numeric.csv), [per-seed metrics](results/part_d/test_per_seed.csv), and [shift results](results/part_d/stress_mean.csv) provide the original numerical outputs directly.

## 5. Repository structure

```text
DLC-Assignment-1-Intrusion-Detection/
├── data/              # Dataset source, exact archive and setup instructions
├── notebooks/         # Complete executed Colab notebook (Parts A–D)
├── report/            # Full academic PDF report with 46 screenshots
├── results/
│   ├── parts_abc/      # Audit, tuning, curves and original restoration archive
│   └── part_d/         # Multi-seed metrics, stress-test plots and original archive
├── src/               # Independent result-archive verification utility
├── .gitignore
├── requirements.txt
└── README.md
```

The two ZIP files contain the complete original run outputs, including model arrays, checkpoints and the split manifest. Selected CSV/JSON/PNG files are also exposed individually so results can be inspected without downloading the archives. The [complete submitted notebook](notebooks/Amirlan_Abdu_DLC_Assignment_1_Parts_ABCD_Clean.ipynb) contains all 30 code cells and their saved execution outputs in chronological order, covering Parts A–D. The original Parts A–C and D result archives remain separate because the second stage restores the first archive. The utility in `src/` checks the archived outputs; it does not reimplement the notebook.

## 6. Reproduce the experiment

1. Obtain the exact supplied processed archive described in [data/README.md](data/README.md). Upload `archive.zip` to `MyDrive/dataset/` in Google Drive.
2. Open the [complete Parts A–D notebook](notebooks/Amirlan_Abdu_DLC_Assignment_1_Parts_ABCD_Clean.ipynb) in Google Colab (or use the Colab badge above), connect to a CPU runtime, mount Drive and run cells in order. The saved outputs can also be inspected without retraining.
3. Cells 1–21 execute Parts A–C and save `Amirlan_Abdu_DLC_Parts_ABC_results.zip` in MyDrive. Cells 22–30 restore that archive, then perform the three-seed benchmark, shift test and error analysis. The final Part D archive is saved automatically.
4. To reproduce only Part D, place the [archived original result](results/parts_abc/Amirlan_Abdu_DLC_Parts_ABC_results.zip) in MyDrive and run cells 22–30. Only restore the project's trusted archive; its serialized model objects must not be loaded from unknown sources.

Original runtime: Google Colab, Python 3.13.18, pandas 2.2.3, scikit-learn 1.6.1, PyTorch 2.14.1+cu130 (CPU execution), two CPU threads and 12.67 GB RAM. The `requirements.txt` lists project dependencies; Colab usually provides them. The exact runtime versions are recorded in the archived metadata. Scores and timing can vary with the runtime and hardware.

For a lightweight integrity check after cloning (Python standard library only):

```bash
python src/verify_artifacts.py
```

This verifies ZIP integrity, matching manifest sizes, group separation, the expected seeds, and consistency of the test confusion counts and metrics. It does not retrain the models.

## 7. Report, references and academic integrity

- [Full assignment report (PDF)](report/Amirlan_Abdu_DLC_Assignment_1_Report.pdf)
- Canadian Institute for Cybersecurity, University of New Brunswick — [CIC-IDS2017 dataset description](https://www.unb.ca/cic/datasets/ids-2017.html).
- Course assignment handout, *Deep Learning in Cybersecurity*, Astana IT University (2026–2027).

Generative AI assistance was used to prepare and debug notebook code and to draft and format documentation. Numerical results are taken from the executed Colab outputs and original archived results rather than generated or estimated.
