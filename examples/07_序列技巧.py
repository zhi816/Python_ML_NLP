"""第 07 章範例：索引、切片、拆包、排序與推導式

請從專案根目錄執行：
    python examples/07_序列技巧.py
"""
tokens = ["我", "正在", "學習", "自然", "語言", "處理"]
print(tokens[0], tokens[-1])
print(tokens[2:5])
print(tokens[::-1])

first, second, *rest = tokens
print(first, second, rest)

lengths = [len(token) for token in tokens]
long_tokens = [token for token in tokens if len(token) >= 2]
sorted_tokens = sorted(tokens, key=len, reverse=True)
print(lengths, long_tokens, sorted_tokens)
