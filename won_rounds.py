from collections.abc import Iterable, Iterator

def won_rounds(results: Iterable[str]) -> Iterator[int]:
    for number, result in enumerate(results, start=1):
        if result == 'W':
            yield number



print(list(won_rounds(iter('LWWL'))))  # → [2, 3]
print(list(won_rounds('')))  # → []
