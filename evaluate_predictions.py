"""Phase 2 evaluation — Group 12, Login Behavior Anomaly Detection.
Compares Sami's model_predictions.csv (ground_truth_label vs predicted_label)
and prints the confusion matrix and metrics for Report 3.
Run:  python evaluate_predictions.py model_predictions.csv
"""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "model_predictions.csv"
df = pd.read_csv(path)

tp = int(((df.ground_truth_label == "anomalous") & (df.predicted_label == "anomalous")).sum())
fn = int(((df.ground_truth_label == "anomalous") & (df.predicted_label == "normal")).sum())
fp = int(((df.ground_truth_label == "normal") & (df.predicted_label == "anomalous")).sum())
tn = int(((df.ground_truth_label == "normal") & (df.predicted_label == "normal")).sum())

precision = tp / (tp + fp) if tp + fp else 0
recall = tp / (tp + fn) if tp + fn else 0
f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
fpr = fp / (fp + tn) if fp + tn else 0
accuracy = (tp + tn) / len(df)

print(f"Records: {len(df)}")
print(f"TP={tp}  FP={fp}  FN={fn}  TN={tn}")
print(f"Precision = {precision:.4f}")
print(f"Recall    = {recall:.4f}")
print(f"F1-Score  = {f1:.4f}")
print(f"False Positive Rate = {fpr * 100:.2f}%")
print(f"Accuracy  = {accuracy * 100:.2f}%")
