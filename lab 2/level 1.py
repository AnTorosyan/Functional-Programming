import re

def split_words(text: str) -> list[str]:
    text = text.lower()
    return re.findall(r'\b\w+\b', text)
