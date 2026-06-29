# Python 3.14 與 C# 14／.NET 10 語法對照

這份速查表服務已有 C# 經驗、正在建立 Python 地基的學習者。請把它當成「概念翻譯器」，不要把 C# 寫法逐字搬進 Python。

官方版本參考：[Python 3.14 文件](https://docs.python.org/3.14/)、[C# 14 新功能](https://learn.microsoft.com/dotnet/csharp/whats-new/csharp-14)、[.NET 10 新功能](https://learn.microsoft.com/dotnet/core/whats-new/dotnet-10/overview)。

## 核心差異

| 主題 | Python 3.14 | C# 14／.NET 10 |
|---|---|---|
| 區塊 | 冒號後靠縮排 | 大括號 `{}` |
| 陳述式結尾 | 通常換行即可 | 通常使用分號 |
| 型別 | 動態型別；提示不強制 | 靜態型別；編譯器檢查 |
| 空值 | `None` | `null` 與 nullable types |
| 布林值 | `True` / `False` | `true` / `false` |
| 邏輯 | `and` / `or` / `not` | `&&` / `||` / `!` |
| 相等 | `==` 比值；`is` 比身分 | `==` 行為依型別／運算子定義；`ReferenceEquals` 比參考 |
| 字串插值 | `f"{name}"` | `$"{name}"` |
| 容器 | `list`、`tuple`、`set`、`dict` | `List<T>`、value tuple、`HashSet<T>`、`Dictionary<TKey,TValue>` |
| 例外 | `try/except/finally` | `try/catch/finally` |
| 資源管理 | `with` | `using` |
| 空值合併 | `x if x is not None else y` | `x ?? y` |
| 模式比對 | `match/case` | `switch` pattern / switch expression |
| 惰性序列 | generator、`yield` | `IEnumerable<T>`、`yield return` |
| 查詢轉換 | 推導式、generator expression | LINQ `Where/Select` |
| 套件 | pip、venv、requirements | NuGet、csproj、dotnet CLI |

## 常見語法並排

### 條件

```python
if score >= 60:
    result = "及格"
else:
    result = "不及格"
```

```csharp
string result = score >= 60 ? "及格" : "不及格";
```

### 走訪並保留索引

```python
for index, value in enumerate(values, start=1):
    print(index, value)
```

```csharp
for (int index = 0; index < values.Count; index++)
    Console.WriteLine($"{index + 1} {values[index]}");
```

### 篩選與轉換

```python
lengths = [len(text) for text in texts if text]
```

```csharp
List<int> lengths = texts.Where(text => !string.IsNullOrEmpty(text))
                         .Select(text => text.Length)
                         .ToList();
```

### 安全解析

```python
try:
    count = int(raw_value)
except ValueError:
    count = None
```

```csharp
int? count = int.TryParse(rawValue, out int parsed) ? parsed : null;
```

## 最容易受 C# 習慣影響的地方

1. **不要加大括號或分號來「修正」Python。** Python 的縮排就是語法。
2. **不要把型別提示當成 C# 型別宣告。** `name: str` 主要給人與工具看，Python 執行期仍可能收到其他型別。
3. **分清楚修改原物件與回傳新物件。** `list.append()` 修改原串列並回傳 None；`sorted()` 回傳新串列。
4. **不要期待所有運算都一樣。** Python 的 `/` 對整數仍回傳 float；C# 的 int/int 是整數除法。
5. **None 不是 null 的純文字替換。** Python 用 `is None`；C# 用 `is null` 或 `== null`，並由 nullable analysis 協助。
6. **pandas/NumPy 沒有標準庫一對一 C# 翻譯。** C# 可用 LINQ、強型別集合或第三方資料框／數值套件，但資料模型和效能特性不同。

## 建議學法

- 先看每章 Python 主範例，口頭說出每一行的輸入與輸出。
- 再看 C# 範例，找「概念相同、語法不同」之處。
- 最後關掉解說，自己從空白儲存格重寫 Python；不要從 C# 逐字翻譯。
