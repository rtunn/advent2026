from pathlib import Path


class ShortestCycle:
    def __init__(self, barcode: str):
        self.barcode = barcode
        self.corpus = list(set((char for char in barcode if char != "?")))

    def _is_cycle(self, curr: str, size: int) -> bool:
        if len(curr) > size:
            raise ValueError("curr exceeds size")
        if len(curr) == size:
            for i in range(len(self.barcode)):
                char = self.barcode[i]
                if char == "?":
                    continue
                candidate_idx = i % size
                if curr[candidate_idx] != char:
                    return False
            return True
        for char in self.corpus:
            tmp = curr + char
            if self._is_cycle(tmp, size):
                return True
        return False

    def get_cycle_size(self) -> int:
        if len(self.corpus) <= 1:
            return 1
        for size in range(1, len(self.barcode) + 1):
            for char in self.corpus:
                if self._is_cycle(char, size):
                    return size
        raise ValueError("No cycle found")


def main():
    input_path = Path(__file__).parent / "input.txt"
    with input_path.open("r") as f:
        barcodes = f.read().splitlines()
    print(sum(ShortestCycle(barcode).get_cycle_size() for barcode in barcodes))


if __name__ == "__main__":
    main()
