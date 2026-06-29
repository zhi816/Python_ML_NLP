"""第 09 章範例：模組、套件、匯入方式與 main guard

請從專案根目錄執行：
    python examples/09_模組與套件.py
"""
import statistics
from collections import Counter

def count_words(words: list[str]) -> Counter[str]:
    return Counter(words)

def main() -> None:
    lengths = [2, 4, 3, 8]
    print("平均長度：", statistics.mean(lengths))
    print("詞頻：", count_words(["Python", "NLP", "Python"]))

if __name__ == "__main__":
    main()
