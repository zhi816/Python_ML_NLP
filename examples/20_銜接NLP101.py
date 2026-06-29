"""第 20 章範例：下一步銜接 NLP101 的學習地圖

請從專案根目錄執行：
    python examples/20_銜接NLP101.py
"""
skills = {
    "Python 基本語法": True,
    "函式與模組": True,
    "檔案與 Unicode": True,
    "NumPy 與 pandas": True,
    "模型訓練": False,  # 本課刻意不包含
}

ready_items = [name for name, completed in skills.items() if completed]
next_items = [name for name, completed in skills.items() if not completed]
print("已完成：", ready_items)
print("後續再學：", next_items)

learning_path = (
    "本教材",
    "NLP101：清理與斷詞",
    "詞頻與 TF-IDF",
    "文字分類",
)
for step, topic in enumerate(learning_path, start=1):
    print(f"{step}. {topic}")
