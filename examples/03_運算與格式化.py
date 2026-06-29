"""第 03 章範例：運算子、型別轉換、輸入輸出與 f-string

請從專案根目錄執行：
    python examples/03_運算與格式化.py
"""
raw_count = "25"                  # 模擬 input() 取得的文字
count = int(raw_count)
batch_size = 8

full_batches = count // batch_size
remainder = count % batch_size
ratio = 7 / count

print(f"文件數：{count}")
print(f"完整批次：{full_batches}，剩餘：{remainder}")
print(f"命中比例：{ratio:.1%}")
print("是否足夠一批：", count >= batch_size)
