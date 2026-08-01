# goit-algo-hw-05

Homework for topic 5 — substring search algorithms.

Comparing three algorithms:
- Boyer-Moore
- Knuth-Morris-Pratt (KMP)
- Rabin-Karp

on two texts from the `data/` folder. Measured time with `timeit`.

## Structure

```text
goit-algo-hw-05/
├── algorithms/
│   ├── boyer_moore.py
│   ├── kmp.py
│   ├── rabin_karp.py
│   └── __init__.py
├── data/
│   ├── article_1.txt
│   └── article_2.txt
├── main.py
└── README.md
```

## How to run

Python 3.10+ is enough, no extra packages needed.

```bash
python3 main.py
```

For each text I take one existing substring and one fictional:

| Text | Existing | Fictional |
|---|---|---|
| Article 1 | `алгоритми сортування` | `неіснуючий алгоритм пошуку Omega` |
| Article 2 | `бінарна діаграма рішень` | `неіснуючий алгоритм пошуку Omega` |

Each measurement is 100 runs, table shows average time of one call.

## Results

Time in microseconds. Numbers jump a bit between runs, but the order stays roughly the same.

### Article 1 (`article_1.txt`, ~12658 chars)

| Algorithm | Existing substring | Fictional substring |
|---|---:|---:|
| Boyer-Moore | 35.593 us | 75.225 us |
| Knuth-Morris-Pratt | 127.460 us | 597.082 us |
| Rabin-Karp | 263.269 us | 1356.352 us |

Fastest here is Boyer-Moore.

### Article 2 (`article_2.txt`, ~17590 chars)

| Algorithm | Existing substring | Fictional substring |
|---|---:|---:|
| Boyer-Moore | 10.427 us | 101.053 us |
| Knuth-Morris-Pratt | 46.531 us | 895.569 us |
| Rabin-Karp | 95.877 us | 1946.168 us |

Again Boyer-Moore is the fastest.

### Sum of all measurements

| Algorithm | Total time |
|---|---:|
| Boyer-Moore | 222.297 us |
| Knuth-Morris-Pratt | 1666.642 us |
| Rabin-Karp | 3661.666 us |

Overall Boyer-Moore wins too.

## Conclusions

1. On both articles Boyer-Moore came out fastest — both when the substring exists and when it doesnt.
2. If I add up all measurements, Boyer-Moore is like 7-8x faster than KMP and around 16x faster than Rabin-Karp. Pretty big difference.
3. I think Boyer-Moore works well on normal text because of the bad character heuristic — it often jumps far ahead, especially when searching for something that isnt there.
4. KMP has nice asymptotics in theory (linear time even in worst case), but on these texts its noticeably slower. Probably because it does more character comparisons.
5. Rabin-Karp turned out the slowest. Its useful if you need to search many patterns at once, but for a single substring the hashing overhead shows up.
6. Fictional substring almost always takes longer — makes sense, you have to scan almost the whole text. For Boyer-Moore this gap is smaller than for the others.

Short version: for normal text search Id go with Boyer-Moore. KMP if you care about worst-case time guarantee. Rabin-Karp more when you need to search many different patterns.
