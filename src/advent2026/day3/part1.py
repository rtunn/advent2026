from pathlib import Path


TRANSLATION = str.maketrans({"#": "1", ".": "0"})


def row_to_bin(row: str) -> int:
    return int(row.strip().translate(TRANSLATION), 2)


def main():
    input_path = Path(__file__).parent / "input.txt"
    with input_path.open("r") as f:
        rows = f.readlines()
    n = len(rows)
    bin_rows = [row_to_bin(row) for row in rows]
    count = 0
    for i in range(n - 1):
        for j in range(i + 1, n):
            mask = bin_rows[i] & bin_rows[j]
            squares_mask = mask & (mask >> (j - i))
            count += squares_mask.bit_count()
    print(count)


if __name__ == "__main__":
    main()
