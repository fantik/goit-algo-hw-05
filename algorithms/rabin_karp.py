# Rabin-Karp algorithm

BASE = 256
MOD = 101


def rabin_karp_search(text: str, pattern: str) -> int:
    # hash the substring and compare, if hash matches — check chars
    if not pattern:
        return 0
    if len(pattern) > len(text):
        return -1

    m = len(pattern)
    n = len(text)
    pattern_hash = 0
    text_hash = 0
    h = 1

    for _ in range(m - 1):
        h = (h * BASE) % MOD

    for i in range(m):
        pattern_hash = (BASE * pattern_hash + ord(pattern[i])) % MOD
        text_hash = (BASE * text_hash + ord(text[i])) % MOD

    for i in range(n - m + 1):
        if pattern_hash == text_hash and text[i : i + m] == pattern:
            return i

        if i < n - m:
            text_hash = (BASE * (text_hash - ord(text[i]) * h) + ord(text[i + m])) % MOD
            if text_hash < 0:
                text_hash += MOD

    return -1
