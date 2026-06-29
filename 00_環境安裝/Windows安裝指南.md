# 第 0 章：Windows 環境安裝

## 目標

完成後，你會有一套不污染其他專案的 Python 3.14 虛擬環境，並能啟動 JupyterLab。

## 1. 安裝官方 Python

1. 開啟 <https://www.python.org/downloads/windows/>。
2. 選擇最新的 **Python 3.14.x stable release**，不要選 3.15 pre-release。
3. 下載 Windows installer (64-bit)。
4. 執行安裝程式，勾選 **Add python.exe to PATH**，再選 Install Now。
5. 關閉舊 PowerShell，重新開啟後檢查：

```powershell
py -3.14 --version
```

應看到 `Python 3.14.x`。若找不到 `py`，重新執行安裝程式並選 Modify，確認 Launcher 與 PATH 已啟用。

## 2. 安裝 VS Code（建議）

安裝 VS Code，再於 Extensions 安裝 Microsoft 發布的 **Python** 與 **Jupyter** 擴充套件。這不是 Python 本身；仍需先完成上一節。

## 3. 建立虛擬環境

在本教材根目錄開啟 PowerShell：

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

成功後命令列開頭會出現 `(.venv)`。虛擬環境只是本專案的 Python 與套件隔離空間，不要手動修改其內部檔案。

如果啟用腳本被 PowerShell 阻擋：

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

`-Scope Process` 只影響目前 PowerShell 視窗，關閉後即失效。

## 4. 安裝套件

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

使用 `python -m pip` 可以確保套件裝進目前啟用的 Python。

## 5. 驗證並啟動

```powershell
python 00_環境安裝\verify_environment.py
jupyter lab
```

瀏覽器開啟後，進入 `notebooks`，從第 01 章開始。

## 每次回來學習

```powershell
cd "本教材所在路徑"
.\.venv\Scripts\Activate.ps1
jupyter lab
```

結束時在 PowerShell 執行 `deactivate`。

## uv 進階選讀

等你理解 Python、pip 與虛擬環境的關係後，可再學 uv 加快環境建立。現在先使用官方 `venv`，少一層抽象會更容易排錯。
