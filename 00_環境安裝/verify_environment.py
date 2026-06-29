"""確認教材環境是否正確安裝。"""

from importlib.metadata import version
from pathlib import Path
import platform
import sys

REQUIRED = {
    "jupyterlab": "4.6.0",
    "numpy": "2.5.0",
    "pandas": "3.0.3",
}

print("Python：", sys.version.split()[0])
print("執行檔：", sys.executable)
print("作業系統：", platform.platform())

if sys.version_info < (3, 14):
    raise SystemExit("請使用 Python 3.14 或更新的穩定版本。")

for package, expected in REQUIRED.items():
    installed = version(package)
    status = "OK" if installed == expected else f"可用，但教材基準為 {expected}"
    print(f"{package}：{installed}（{status}）")

root = Path(__file__).resolve().parents[1]
required_paths = [root / "notebooks", root / "examples", root / "data"]
missing = [str(path) for path in required_paths if not path.exists()]
if missing:
    raise SystemExit(f"缺少教材目錄：{missing}")

print("環境與教材目錄檢查完成。")
