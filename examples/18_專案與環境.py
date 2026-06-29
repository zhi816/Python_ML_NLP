"""第 18 章範例：專案結構、虛擬環境、相對／絕對路徑與可重複執行

請從專案根目錄執行：
    python examples/18_專案與環境.py
"""
import json
import random
from pathlib import Path

root = Path(__file__).resolve().parents[1]
config_path = root / "data" / "config.json"
config = json.loads(config_path.read_text(encoding="utf-8"))

random.seed(config["random_seed"])
items = ["文件甲", "文件乙", "文件丙"]
random.shuffle(items)

print("專案根目錄：", root.resolve())
print("設定：", config)
print("可重複順序：", items)
