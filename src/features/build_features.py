import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report
from typing import Tuple

TEXT_COL = "description"
CATS = ["category","country"]
NUMS = ["contract_value","kpi_on_time_rate","kpi_defect_rate","lead_time_days","amendments_count","complaints_count","delayed_days","red_flags_count"]
Y = "risk_label"

def split_and_vectorize(df: pd.DataFrame, test_size: float = 0.25, random_state: int = 42):
    X = df[[TEXT_COL] + CATS + NUMS].copy()
    y = df[Y].astype(int)

    text_pipe = Pipeline([("tfidf", TfidfVectorizer(max_features=5000, ngram_range=(1,2), min_df=2))])
    cat_pipe = Pipeline([("oh", OneHotEncoder(handle_unknown="ignore"))])
    num_pipe = Pipeline([("scaler", StandardScaler(with_mean=False))])

    pre = ColumnTransformer([
        ("text", text_pipe, TEXT_COL),
        ("cat", cat_pipe, CATS),
        ("num", num_pipe, NUMS),
    ])

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, stratify=y, random_state=random_state)
    return pre, X_train, X_test, y_train, y_test

if __name__ == "__main__":
    src = "data/processed/procurement_clean.csv"
    df = pd.read_csv(src)
    pre, X_train, X_test, y_train, y_test = split_and_vectorize(df)
    print("Train/Test sizes:", X_train.shape, X_test.shape)
