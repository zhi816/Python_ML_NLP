"""第 10 章範例：例外處理、除錯、斷言與基礎 logging

請從專案根目錄執行：
    python examples/10_錯誤與除錯.py
"""
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def parse_count(raw_value: str) -> int | None:
    try:
        count = int(raw_value)
    except ValueError:
        logging.warning("無法把 %r 轉成整數", raw_value)
        return None
    else:
        logging.info("成功讀取數量：%d", count)
        return count

result = parse_count("12")
assert result is None or result >= 0, "數量不應為負數"
print(result)
