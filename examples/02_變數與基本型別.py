"""第 02 章範例：變數、命名、數字、字串、布林值與 None

請從專案根目錄執行：
    python examples/02_變數與基本型別.py
"""
document_count = 120              # int：整數
average_length = 18.5             # float：浮點數
sample_text = "今天捷運很準時"      # str：字串
is_cleaned = False                # bool：布林值
model_result = None               # NoneType：尚無結果

for value in (document_count, average_length, sample_text, is_cleaned, model_result):
    print(repr(value), "=>", type(value).__name__)

print("是否尚無結果：", model_result is None)
