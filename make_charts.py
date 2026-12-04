"""Phase 2 charts for Group 12 Report 3.
Numbers are the verified counts from Sami's model_predictions.csv
(2,000 testing records): TP=54, FP=81, FN=102, TN=1763.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = "charts"

# ---------- Chart 1: Confusion matrix ----------
cm = np.array([[1763, 81], [102, 54]])  # rows: actual Normal/Anomalous, cols: predicted Normal/Anomalous
fig, ax = plt.subplots(figsize=(6, 5))
im = ax.imshow(cm, cmap="Blues")
ax.set_xticks([0, 1], labels=["Predicted\nNormal", "Predicted\nAnomalous"])
ax.set_yticks([0, 1], labels=["Actual\nNormal", "Actual\nAnomalous"])
labels = [["TN = 1,763", "FP = 81"], ["FN = 102", "TP = 54"]]
for i in range(2):
    for j in range(2):
        ax.text(j, i, labels[i][j], ha="center", va="center",
                color="white" if cm[i, j] > cm.max() / 2 else "black", fontsize=12, fontweight="bold")
ax.set_title("Chart 1 — Confusion Matrix (2,000 testing records)")
fig.colorbar(im, ax=ax, shrink=0.85)
fig.tight_layout()
fig.savefig(f"{OUT}/chart1_confusion_matrix.png", dpi=200)
plt.close(fig)

# ---------- Chart 2: Actual vs Predicted ----------
cats = ["Normal", "Anomalous"]
actual = [1844, 156]
predicted = [1865, 135]
x = np.arange(len(cats))
fig, ax = plt.subplots(figsize=(6, 5))
b1 = ax.bar(x - 0.2, actual, 0.4, label="Actual (ground truth)", color="#4472C4")
b2 = ax.bar(x + 0.2, predicted, 0.4, label="Predicted by model", color="#ED7D31")
ax.bar_label(b1, padding=3)
ax.bar_label(b2, padding=3)
ax.set_xticks(x, cats)
ax.set_ylabel("Number of logins")
ax.set_title("Chart 2 — Actual vs Predicted Logins (testing set)")
ax.legend()
ax.set_ylim(0, 2100)
fig.tight_layout()
fig.savefig(f"{OUT}/chart2_actual_vs_predicted.png", dpi=200)
plt.close(fig)

# ---------- Chart 3: Detection by scenario type ----------
scenarios = ["Unusual\nregion", "Unfamiliar\ndevice", "Unusual\nlogin hour",
             "Repeated failed\nattempts", "Login frequency\nspike"]
detected = [26, 17, 7, 3, 1]
missed = [7, 7, 28, 27, 33]
x = np.arange(len(scenarios))
fig, ax = plt.subplots(figsize=(8, 5))
b1 = ax.bar(x, detected, 0.55, label="Detected (correct)", color="#70AD47")
b2 = ax.bar(x, missed, 0.55, bottom=detected, label="Missed", color="#C00000")
ax.bar_label(b1, label_type="center", color="white", fontweight="bold")
ax.bar_label(b2, label_type="center", color="white", fontweight="bold")
ax.set_xticks(x, scenarios, fontsize=9)
ax.set_ylabel("Actual anomalous logins")
ax.set_title("Chart 3 — Which Attack Types the Model Detected vs Missed")
ax.legend()
fig.tight_layout()
fig.savefig(f"{OUT}/chart3_detection_by_scenario.png", dpi=200)
plt.close(fig)

print("3 charts saved to", OUT)
