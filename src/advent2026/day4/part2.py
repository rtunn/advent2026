from pathlib import Path


class ShortestCycle:
    def __init__(self, barcode: str):
        self.barcode = barcode

    def _is_cycle(self, size: int) -> bool:
        for offset in range(size):
            seen = None
            for i in range(offset, len(self.barcode), size):
                char = self.barcode[i]
                if char == "?":
                    continue
                if seen is None:
                    seen = char
                    continue
                if seen != char:
                    return False
        return True

    def get_cycle_size(self) -> int:
        for size in range(1, len(self.barcode) + 1):
            if self._is_cycle(size):
                return size
        raise ValueError("No cycle found")


def main():
    input_path = Path(__file__).parent / "input.txt"
    with input_path.open("r") as f:
        barcodes = f.read().splitlines()
    barcode = ''.join(barcodes)
    print(ShortestCycle(barcode).get_cycle_size())


if __name__ == "__main__":
    main()
