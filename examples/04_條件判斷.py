"""第 04 章範例：if、elif、else 與條件判斷

請從專案根目錄執行：
    python examples/04_條件判斷.py
"""
text = "這堂課很清楚"
length = len(text)

if length == 0:
    category = "空文字"
elif length < 10:
    category = "短文字"
else:
    category = "長文字"
print(category)

status = "clean"
match status:
    case "raw":
        message = "尚未清理"
    case "clean":
        message = "已完成清理"
    case _:
        message = "未知狀態"
print(message)
