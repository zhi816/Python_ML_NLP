"""第 12 章範例：Unicode、中文文字、字串清理與正規表示式

請從專案根目錄執行：
    python examples/12_中文文字與正規表示式.py
"""
import re

raw_text = "  Python 3.14   很好用！聯絡 test@example.com  "
cleaned = " ".join(raw_text.split())
emails = re.findall(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", cleaned)
numbers = re.findall(r"\d+(?:\.\d+)?", cleaned)
chinese_chars = re.findall(r"[\u4e00-\u9fff]", cleaned)

encoded = cleaned.encode("utf-8")
decoded = encoded.decode("utf-8")
print(cleaned)
print(emails, numbers, "中文字數：", len(chinese_chars))
print(decoded == cleaned)
