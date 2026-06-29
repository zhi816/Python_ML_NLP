"""第 15 章範例：NumPy：陣列、shape、dtype、索引、遮罩與向量化

請從專案根目錄執行：
    python examples/15_NumPy基礎.py
"""
import numpy as np

lengths = np.array([5, 12, 8, 20], dtype=np.int64)
matrix = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])

print("shape/dtype：", lengths.shape, lengths.dtype)
print("前兩項：", lengths[:2])
print("長文字：", lengths[lengths >= 10])
print("標準化比例：", lengths / lengths.max())
print("每欄平均：", matrix.mean(axis=0))
print("每列總和：", matrix.sum(axis=1))
