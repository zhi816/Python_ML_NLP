"""第 13 章範例：類別、物件、方法與 dataclass 的必要基礎

請從專案根目錄執行：
    python examples/13_類別與資料類別.py
"""
from dataclasses import dataclass, field

@dataclass(slots=True)
class Document:
    text: str
    label: str | None = None
    tokens: list[str] = field(default_factory=list)

    def character_count(self) -> int:
        return len(self.text)

    def add_token(self, token: str) -> None:
        self.tokens.append(token)

document = Document(text="我正在學 Python", label="學習")
document.add_token("Python")
print(document)
print("字元數：", document.character_count())
