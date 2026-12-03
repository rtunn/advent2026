from pathlib import Path


def row_to_bin(row: str) -> int:
    mask = 0
    for char in row:
        if char not in ("#", "."):
            continue
        mask = (mask << 1) | (1 if char == "#" else 0)
    return mask


def delta_filled(mask: int, k: int) -> bool:
    if mask & 1 and (mask >> k) & 1:
        return True
    return False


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
            while mask:
                if delta_filled(mask, j - i):
                    count += 1
                mask = (mask >> 1)
    print(count)


if __name__ == "__main__":
    main()
