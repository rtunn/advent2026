from collections import Counter
from pathlib import Path

def main():
    input_path = Path(__file__).parent / "input.txt"
    with input_path.open() as f:
        ids = f.readlines()
    counter = Counter(ids)
    product = 1
    for id, _ in counter.most_common(3):
        product *= int(id)
    print(product)


if __name__ == "__main__":
    main()
