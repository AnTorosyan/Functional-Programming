from collections import Counter

def count_word_frequencies(words: list[str]) -> dict[str, int]:
    return dict(Counter(words))
