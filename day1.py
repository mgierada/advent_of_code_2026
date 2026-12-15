from collections import Counter
from functools import reduce
from pathlib import Path

input: list[int] = []

most_commot: int = 0


def read_input(input_path: Path) -> list[int]:
    with open(file=input_path, mode="r") as f:
        content = f.readlines()
    return list(map(int, content))


def main(most_commot: int) -> int:
    input_path: Path = Path(__file__).parent / "day1_input.txt"
    input = read_input(input_path=input_path)
    counter: Counter[int] = Counter(input)
    vals: list[int] = []
    for el in counter.most_common()[-3:]:
        val, _ = el
        vals.append(val)
    return reduce(lambda res, curr: res * curr, vals)


if __name__ == "__main__":
    print(main(most_commot=most_commot))
