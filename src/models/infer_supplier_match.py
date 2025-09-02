import os
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

FIG_DIR = "reports/figures"
TAB_DIR = "reports/tables"
os.makedirs(FIG_DIR, exist_ok=True)
os.makedirs(TAB_DIR, exist_ok=True)

def build_supplier_profiles(df: pd.DataFrame):
    agg = df.groupby("supplier_name")["description"].apply(lambda s: " ".join(s.astype(str))).reset_index()
    return agg

def recommend_suppliers(df: pd.DataFrame, tender_text: str, top_k: int = 10):
    profiles = build_supplier_profiles(df)
    corpus = profiles["description"].tolist() + [tender_text]
    vect = TfidfVectorizer(max_features=5000, ngram_range=(1,2), min_df=2)
    X = vect.fit_transform(corpus)
    sims = cosine_similarity(X[-1], X[:-1]).flatten()
    profiles["similarity"] = sims
    top = profiles.sort_values("similarity", ascending=False).head(top_k)
    top.to_csv(os.path.join(TAB_DIR, "supplier_recommendations.csv"), index=False)
    return top

if __name__ == "__main__":
    df = pd.read_csv("data/processed/procurement_clean.csv")
    tender_text = "cloud migration and cybersecurity operations for datacenter modernization with strict SLAs"
    top = recommend_suppliers(df, tender_text)
    print(top.head())
