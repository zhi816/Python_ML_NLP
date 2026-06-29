"""第 14 章範例：iterable、iterator、generator 與惰性處理

請從專案根目錄執行：
    python examples/14_迭代器與生成器.py
"""
from collections.abc import Iterable, Iterator

def non_empty_lines(lines: Iterable[str]) -> Iterator[str]:
    for line in lines:
        cleaned = line.strip()
        if cleaned:
            yield cleaned

raw_lines = ["第一行\n", "   ", "第二行\n"]
generator = non_empty_lines(raw_lines)
print(next(generator))
print(list(generator))

squares = (number ** 2 for number in range(5))
print(sum(squares))
