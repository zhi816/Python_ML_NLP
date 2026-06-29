# Python ML／NLP 基礎：從零建立可用的 Python 地基

這是一套給完全新手、也適合具有 C# 背景學習者的繁體中文課程。它只挑選機器學習與自然語言處理開發最常用的 Python 能力，先把語法、資料結構、檔案處理、NumPy 與 pandas 練熟；**本教材不訓練任何機器學習模型**。

## 逐行陪讀版特色

- 每個程式碼儲存格後都有逐行表格，包含空白行、縮排、指定、控制流程與函式呼叫。
- 每章都有「函式與方法字典」，明確說明輸入、回傳值、副作用及 C# 對應。
- 每章使用 C# 14／.NET 10 寫出同概念範例，並指出不能直接逐字翻譯的差異。
- 全課速查請看 [`Python與CSharp語法對照.md`](Python與CSharp語法對照.md)。

> 建議做法：先執行程式，再遮住逐行解說，自己口頭說明每一行。能講清楚資料如何流動，才算真的理解。

## 使用版本

- Python 3.14.6（目前穩定版；不要安裝 3.15 預覽版）
- JupyterLab 4.6.0
- NumPy 2.5.0
- pandas 3.0.3

版本基準核對日期：2026-06-23。未來若官方發布新的穩定修正版，可使用同一個 Python 3.14 系列的更新版本。

## 先完成環境安裝

1. 閱讀 [`00_環境安裝/Windows安裝指南.md`](00_環境安裝/Windows安裝指南.md)。
2. 在本資料夾開啟 PowerShell。
3. 建立並啟用虛擬環境：

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

4. 驗證環境並啟動教材：

```powershell
python 00_環境安裝\verify_environment.py
jupyter lab
```

PowerShell 提示無法執行啟用腳本時，只針對目前視窗執行：

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 如何學習

- 由 `notebooks/01_...` 開始，按編號完成到第 20 章。
- 每章先讀觀念，再逐格執行程式，最後先自己完成練習才展開答案。
- `examples/` 內是可獨立執行的同章 `.py` 範例。
- 建議每次 45～60 分鐘，每週學 3～4 章；約 5～7 週完成。
- 執行範例時請停留在**專案根目錄**，例如：

```powershell
python examples\05_迴圈.py
```

## 學習路線

| 階段 | 章節 | 內容 |
|---|---:|---|
| 起步 | 01～05 | 執行程式、型別、運算、條件、迴圈 |
| Python 核心 | 06～10 | 容器、序列技巧、函式、模組、除錯 |
| 文字與設計 | 11～14 | 檔案、Unicode、類別、生成器 |
| 資料工具 | 15～17 | NumPy、pandas 與資料整理 |
| 整合 | 18～20 | 專案習慣、文字流程、銜接 NLP101 |

## 現代 Python 寫法

教材使用 `match/case`、`list[str]`、`X | None`、`pathlib`、`dataclass(slots=True)`、`zip(strict=True)`、結構化拆包與 f-string。日期時間請使用帶時區資訊的寫法，例如 `datetime.now(timezone.utc)`，不要再使用產生 naive UTC 時間的 `datetime.utcnow()`。路徑不以字串硬組，文字檔一律明確指定 UTF-8。

## 資料與輸出

`data/` 只含自行撰寫的小型教學資料。第 19 章會建立 `data/processed_corpus.csv`，可安全刪除後重新執行產生。

## 常見排錯順序

1. 確認命令列開頭有 `(.venv)`。
2. 執行 `python --version`，確認是 3.14.x。
3. 使用 `python -m pip`，避免 pip 指向另一套 Python。
4. 從錯誤訊息最下方讀例外類型，再找第一個屬於自己的檔案行號。
5. Notebook 狀態混亂時重新啟動 Kernel，並由上到下執行全部儲存格。

## 下一步

完成第 20 章後，再進入同層目錄的 `NLP101`。先學文字清理與斷詞，再學詞頻、TF-IDF 和文字分類；遇到 Python 語法障礙就回來查對應章節。
