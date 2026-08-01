# Knuth-Morris-Pratt algorithm


def compute_lps(pattern: str) -> list[int]:
    # LPS = longest proper prefix that is also a suffix
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length != 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1

    return lps


def kmp_search(text: str, pattern: str) -> int:
    # finds first occurrence of pattern in text, returns index or -1
    if not pattern:
        return 0
    if len(pattern) > len(text):
        return -1

    lps = compute_lps(pattern)
    i = 0
    j = 0
    n = len(text)
    m = len(pattern)

    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == m:
                return i - j
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1

    return -1
