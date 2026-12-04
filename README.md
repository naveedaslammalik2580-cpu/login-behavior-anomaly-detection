# Login Behavior Anomaly Detection

**Group 12 — MNS University of Agriculture, Multan**
BS Data Science, 5th Semester

| Member | Roll Number | Work |
|---|---|---|
| Sami Ullah | 2024-UAM-4625 | Dataset preparation and model training |
| Naveed Aslam | 2024-UAM-4620 | Evaluation, results and repository |
| Muhammad Aqib | 2024-UAM-4603 | Final report preparation and submission |

## About the project

The system learns the normal login behaviour of users and flags logins that look unusual, so that possible attacks can be identified. It is an offline experiment on a synthetic dataset of 10,000 login records (100 users, 60 days). An Isolation Forest model was trained on five features selected in Report 2: `hour_of_day`, `failed_attempts_24h`, `is_new_device`, `is_new_location`, and `minutes_since_last_login`.

## Results (2,000 testing records)

| Metric | Value |
|---|---|
| Precision | 0.40 |
| Recall | 0.35 |
| F1-Score | 0.37 |
| False Positive Rate | 4.39% |
| Accuracy | 90.85% |

The model detects unusual location and device changes well, but misses most behaviour-based anomalies. Full details are in the report (`Group12_Report3_FINAL.pdf`).

## Files

- `Sami_Ullah_Phase1_Google_Colab.ipynb` — dataset cleaning, split and model training notebook
- `Naveed_Aslam_Phase2_Evaluation.ipynb` — evaluation notebook (confusion matrix, metrics, charts)
- `evaluate_predictions.py` — evaluation script used for the metrics
- `make_charts.py` — script used to create the result charts
- `synthetic_login_dataset_10000.csv` — original dataset
- `cleaned_login_dataset.csv`, `training_records.csv`, `testing_records.csv` — prepared data
- `model_predictions.csv` — model predictions on the testing records
- `login_anomaly_model.pkl` — trained model
- `evaluation_metrics.csv`, `training_summary.txt` — result files
- `charts/` — the three result charts
- `Group12_Report3_FINAL.pdf` — Report 3 (Implementation Progress)

## How to run

1. Install the requirements: `pip install -r requirements.txt`
2. Run the training notebook first, then the evaluation notebook, or run `python evaluate_predictions.py` with `model_predictions.csv` in the same folder.
