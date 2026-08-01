# Compare substring search algorithms:
# Boyer-Moore, Knuth-Morris-Pratt and Rabin-Karp

from __future__ import annotations

import timeit
from pathlib import Path

from algorithms import boyer_moore_search, kmp_search, rabin_karp_search

DATA_DIR = Path(__file__).resolve().parent / "data"
NUMBER_OF_RUNS = 100

ALGORITHMS = {
    "Boyer-Moore": boyer_moore_search,
    "Knuth-Morris-Pratt": kmp_search,
    "Rabin-Karp": rabin_karp_search,
}

# existing patterns from the texts + fictional ones (that definitely arent there)
PATTERNS: dict[str, dict[str, str]] = {
    "article_1.txt": {
        "existing": "алгоритми сортування",
        "fictional": "неіснуючий алгоритм пошуку Omega",
    },
    "article_2.txt": {
        "existing": "бінарна діаграма рішень",
        "fictional": "неіснуючий алгоритм пошуку Omega",
    },
}


def load_text(filename: str) -> str:
    return (DATA_DIR / filename).read_text(encoding="utf-8")


def measure(func, text: str, pattern: str, number: int = NUMBER_OF_RUNS) -> float:
    # average time of one call in seconds
    total = timeit.timeit(lambda: func(text, pattern), number=number)
    return total / number


def run_benchmark() -> dict[str, dict[str, dict[str, float]]]:
    results: dict[str, dict[str, dict[str, float]]] = {}

    for filename, patterns in PATTERNS.items():
        text = load_text(filename)
        results[filename] = {}

        print(f"\n=== {filename} (text length: {len(text)} chars) ===")

        for pattern_type, pattern in patterns.items():
            results[filename][pattern_type] = {}
            print(f"\nPattern ({pattern_type}): {pattern!r}")

            for name, func in ALGORITHMS.items():
                position = func(text, pattern)
                avg_time = measure(func, text, pattern)
                results[filename][pattern_type][name] = avg_time
                found = "found" if position != -1 else "not found"
                print(
                    f"  {name:22} | position: {position:>6} ({found}) | "
                    f"average time: {avg_time * 1_000_000:.3f} us"
                )

    return results


def find_fastest(times: dict[str, float]) -> str:
    return min(times, key=times.get)


def summarize(results: dict[str, dict[str, dict[str, float]]]) -> None:
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)

    overall_totals: dict[str, float] = {name: 0.0 for name in ALGORITHMS}

    for filename, by_pattern in results.items():
        print(f"\nFile: {filename}")
        file_totals: dict[str, float] = {name: 0.0 for name in ALGORITHMS}

        for pattern_type, times in by_pattern.items():
            fastest = find_fastest(times)
            print(f"  Fastest for «{pattern_type}»: {fastest}")
            for name, value in times.items():
                file_totals[name] += value
                overall_totals[name] += value

        fastest_file = find_fastest(file_totals)
        print(f"  >>> Fastest for this text overall: {fastest_file}")
        for name, total in sorted(file_totals.items(), key=lambda item: item[1]):
            print(f"      {name}: {total * 1_000_000:.3f} us (sum of two measurements)")

    fastest_overall = find_fastest(overall_totals)
    print(f"\n>>> Fastest algorithm overall: {fastest_overall}")
    for name, total in sorted(overall_totals.items(), key=lambda item: item[1]):
        print(f"    {name}: {total * 1_000_000:.3f} us (sum of all measurements)")


def main() -> None:
    print(
        f"Substring search algorithms comparison "
        f"(timeit, {NUMBER_OF_RUNS} runs per measurement)"
    )
    results = run_benchmark()
    summarize(results)


if __name__ == "__main__":
    main()
