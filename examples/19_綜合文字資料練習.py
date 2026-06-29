"""第 19 章範例：綜合練習：讀取中文語料、清理、統計與輸出結果

請從專案根目錄執行：
    python examples/19_綜合文字資料練習.py
"""
from collections.abc import Iterable, Iterator
from pathlib import Path
import pandas as pd

def clean_lines(lines: Iterable[str], min_length: int = 2) -> Iterator[str]:
    for line in lines:
        cleaned = " ".join(line.split())
        if len(cleaned) >= min_length:
            yield cleaned

root = Path(__file__).resolve().parents[1]
input_path = root / "data" / "corpus.txt"
lines = input_path.read_text(encoding="utf-8").splitlines()
cleaned = list(clean_lines(lines))

result = pd.DataFrame({"text": cleaned})
result["character_count"] = result["text"].str.len()
result["contains_python"] = result["text"].str.contains("Python", case=False, regex=False)

output_path = root / "data" / "processed_corpus.csv"
result.to_csv(output_path, index=False, encoding="utf-8-sig")
print(result)
print("已輸出：", output_path)
