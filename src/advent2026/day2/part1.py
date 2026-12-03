from pathlib import Path

class Node:
    def __init__(self, char: str):
        self.char = char
        self.next = None


def main():
    input_path = Path(__file__).parent / "input.txt"
    with input_path.open("r") as f:
        program = f.read()

    head = Node("r")
    curr = head
    for char in ("o", "y", "g", "b", "v"):
        tmp = Node(char)
        curr.next = tmp
        curr = tmp
    curr.next = head
    count = 0
    curr = head
    for char in program:
        if curr.char == char:
            count += 6
            continue
        while curr.char != char:
            count += 1
            curr = curr.next
    print(count)


if __name__ == "__main__":
    main()
