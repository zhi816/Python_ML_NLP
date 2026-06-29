"""第 06 章範例：串列、元組、集合、字典與常用操作

請從專案根目錄執行：
    python examples/06_容器型別.py
"""
tokens = ["我", "喜歡", "Python", "Python"]
point = (25.0, 121.5)
unique_tokens = set(tokens)
document = {"id": 1, "text": "我喜歡 Python", "label": "正面"}

tokens.append("！")
document["length"] = len(document["text"])

print("串列：", tokens)
print("元組：", point)
print("去重集合：", unique_tokens)
print("字典：", document)
print("安全取值：", document.get("author", "未知"))
