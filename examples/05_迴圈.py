"""第 05 章範例：for、while、range、enumerate、zip

請從專案根目錄執行：
    python examples/05_迴圈.py
"""
sentences = ["今天天氣很好", "Python 很實用", "準備學 NLP"]
labels = ["生活", "技術", "學習"]

for index, sentence in enumerate(sentences, start=1):
    print(index, sentence, len(sentence))

for sentence, label in zip(sentences, labels, strict=True):
    print(f"{label}: {sentence}")

countdown = 3
while countdown > 0:
    print("剩餘", countdown)
    countdown -= 1
