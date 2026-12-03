import heapq
import math
from collections import Counter
from pathlib import Path
from typing import Literal

def main():
    most: str = input("Enter 'y' for most common or 'n' for least common: ")
    input_path = Path(__file__).parent / "input.txt"
    with input_path.open() as f:
        ids = [int(id) for id in f.readlines()]
    counter = Counter(ids)
    key = lambda x: x[1]
    if most.lower() != "y":
        key = lambda x: x[1] * -1
    top_3 = heapq.nlargest(3, counter.items(), key=key)
    print(math.prod((id for id, _ in top_3)))


if __name__ == "__main__":
    main()
