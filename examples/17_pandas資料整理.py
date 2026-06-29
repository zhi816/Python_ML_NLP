"""第 17 章範例：缺失值、重複值、文字欄位、groupby、merge 與資料整理

請從專案根目錄執行：
    python examples/17_pandas資料整理.py
"""
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
reviews = pd.read_csv(root / "data" / "reviews.csv", encoding="utf-8")
labels = pd.read_csv(root / "data" / "labels.csv", encoding="utf-8")

print("缺失值：\n", reviews.isna().sum())
clean = reviews.drop_duplicates(subset=["text", "score"]).copy()
clean["text"] = clean["text"].fillna("（缺少文字）").str.strip()

summary = clean.groupby("label_id", as_index=False).agg(
    review_count=("id", "count"),
    average_score=("score", "mean"),
)
result = summary.merge(labels, on="label_id", how="left", validate="many_to_one")
print(result)
