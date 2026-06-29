"""第 08 章範例：函式、參數、回傳值、作用域、lambda 與型別提示

請從專案根目錄執行：
    python examples/08_函式.py
"""
def normalize_text(text: str, *, lowercase: bool = True) -> str:
    """移除前後空白，並視需要轉成小寫。"""
    cleaned = text.strip()
    return cleaned.lower() if lowercase else cleaned

def add_token(token: str, tokens: list[str] | None = None) -> list[str]:
    result = [] if tokens is None else tokens.copy()
    result.append(token)
    return result

samples = [" Python ", "NLP", " data "]
print([normalize_text(item) for item in samples])
print(sorted(samples, key=lambda item: len(item.strip())))
print(add_token("自然語言"))
