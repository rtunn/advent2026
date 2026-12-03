from collections import Counter
from pathlib import Path

class Node:
    def __init__(self, char: str):
        self.char = char
        self.next = None
        self.prev = None


def main():
    input_path = Path(__file__).parent / "input.txt"
    with input_path.open("r") as f:
        program = f.read()

    head = Node("r")
    curr = head
    for char in ("o", "y", "g", "b", "v"):
        tmp = Node(char)
        tmp.prev = curr
        curr.next = tmp
        curr = tmp
    curr.next = head
    head.prev = curr
    curr = head
    count = 0
    remaining = len(program)
    counter = Counter((char for char in program))
    while remaining:
        remaining -= 1
        if counter[curr.char] > 0:
            counter[curr.char] -= 1
            count += 6
            continue
        pointer = curr.prev
        p_count = 0
        while pointer.char != curr.char:
            p_count += 1
            if counter[pointer.char] == 0:
                pointer = pointer.prev
                continue
            break
        count += 6 - p_count
        curr = pointer
    print(count)


if __name__ == "__main__":
    main()
