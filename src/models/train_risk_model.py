import os
import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, confusion_matrix, classification_report, RocCurveDisplay
from sklearn.pipeline import Pipeline
import matplotlib.pyplot as plt

from src.features.build_features import split_and_vectorize

FIG_DIR = "reports/figures"
TAB_DIR = "reports/tables"
os.makedirs(FIG_DIR, exist_ok=True)
os.makedirs(TAB_DIR, exist_ok=True)

def train(df: pd.DataFrame, random_state: int = 42):
    pre, X_train, X_test, y_train, y_test = split_and_vectorize(df, random_state=random_state)
    clf = LogisticRegression(max_iter=200, n_jobs=None)
    pipe = Pipeline([("pre", pre), ("clf", clf)])
    pipe.fit(X_train, y_train)

    # Predictions & metrics
    proba = pipe.predict_proba(X_test)[:,1]
    preds = (proba >= 0.5).astype(int)
    auc = roc_auc_score(y_test, proba)

    # Save metrics
    with open(os.path.join(TAB_DIR, "risk_metrics.txt"), "w") as f:
        f.write(f"ROC-AUC: {auc:.3f}\n")
        f.write(classification_report(y_test, preds))

    # Confusion matrix plot
    cm = confusion_matrix(y_test, preds)
    fig = plt.figure()
    plt.imshow(cm, interpolation='nearest')
    plt.title("Confusion Matrix (Risk Model)")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    for (i, j), v in np.ndenumerate(cm):
        plt.text(j, i, str(v), ha='center', va='center')
    plt.tight_layout()
    fig_path = os.path.join(FIG_DIR, "confusion_matrix.png")
    plt.savefig(fig_path, dpi=160)
    plt.close(fig)

    # ROC curve
    fig2 = plt.figure()
    RocCurveDisplay.from_predictions(y_test, proba)
    plt.title("ROC Curve (Risk Model)")
    plt.tight_layout()
    roc_path = os.path.join(FIG_DIR, "roc_curve.png")
    plt.savefig(roc_path, dpi=160)
    plt.close(fig2)

    # Persist model
    os.makedirs("models", exist_ok=True)
    joblib.dump(pipe, "models/risk_model.joblib")
    return auc

if __name__ == "__main__":
    df = pd.read_csv("data/processed/procurement_clean.csv")
    auc = train(df)
    print("ROC-AUC:", auc)
