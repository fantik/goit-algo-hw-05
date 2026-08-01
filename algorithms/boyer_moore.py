# Boyer-Moore algorithm (bad character heuristic)

def build_bad_char_table(pattern: str) -> dict[str, int]:
    # shift table for the "bad" character
    table: dict[str, int] = {}
    for i, char in enumerate(pattern):
        table[char] = i
    return table


def boyer_moore_search(text: str, pattern: str) -> int:
    # returns index of first match, or -1 if not found
    if not pattern:
        return 0
    if len(pattern) > len(text):
        return -1

    bad_char = build_bad_char_table(pattern)
    m = len(pattern)
    n = len(text)
    shift = 0

    while shift <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[shift + j]:
            j -= 1

        if j < 0:
            return shift

        bad_char_shift = j - bad_char.get(text[shift + j], -1)
        shift += max(1, bad_char_shift)

    return -1
