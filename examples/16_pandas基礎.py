"""第 16 章範例：pandas：Series、DataFrame、讀檔、篩選與欄位操作

請從專案根目錄執行：
    python examples/16_pandas基礎.py
"""
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
reviews = pd.read_csv(root / "data" / "reviews.csv", encoding="utf-8")

print(reviews.head())
print(reviews.dtypes)

reviews["text_length"] = reviews["text"].fillna("").str.len()
positive = reviews.loc[reviews["score"] >= 4, ["id", "text", "text_length"]]
print(positive)

scores = pd.Series([5, 3, 4], name="score")
print("平均分數：", scores.mean())
