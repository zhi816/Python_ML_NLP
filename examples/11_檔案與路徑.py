"""第 11 章範例：檔案、pathlib、context manager、TXT／CSV／JSON

請從專案根目錄執行：
    python examples/11_檔案與路徑.py
"""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
data_dir = root / "data"

text = (data_dir / "corpus.txt").read_text(encoding="utf-8")
print(text.splitlines()[:2])

with (data_dir / "reviews.csv").open(encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))
print(rows[0])

config = json.loads((data_dir / "config.json").read_text(encoding="utf-8"))
print(config)
