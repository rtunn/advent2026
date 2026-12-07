"""
Day 5 Part 2
Sum of reachable values using BFS

B = # of buttons
D = max # of digits in val string = log10(9999) ~= 4
V = max # of reachable values = 9999 + 1 = 10,000

Time Complexity = O(B * D * V)
Space Complexity = O(B + D + V)
"""


from functools import partial
from pathlib import Path
from typing import Callable


MAX_VALUE = 9999


def _to_oct(val: int) -> int:
    tmp = int(oct(val)[2:])
    if tmp > MAX_VALUE:
        return val
    return tmp


def _bksp(val: int) -> int:
    return val // 10


def _mult(val: int, multiplier: int) -> int:
    tmp = val * multiplier
    if tmp > 9999:
        return val
    return tmp


def _div(val: int, divisor: int) -> int:
    return val // divisor


def _replace_digit(val: int, initial: str, final: str) -> int:
    tmp = int(str(val).replace(initial, final))
    if tmp > MAX_VALUE:
        return val
    return tmp


def _append(val: int, element: int) -> int:
    tmp = val * 10 + element
    if tmp > MAX_VALUE:
        return val
    return tmp


def _convert_op(button: str) -> Callable[[int], int]:
    inner = button.replace("[", "").replace("]", "")
    if inner == "oct":
        return _to_oct
    if inner == "bksp":
        return _bksp
    if inner.startswith("*"):
        multiplier = int(inner[1:])
        return partial(_mult, multiplier=multiplier)
    if inner.startswith("/"):
        divisor = int(inner[1:])
        if divisor == 0:
            raise ValueError("Cannot divide by 0")
        return partial(_div, divisor=divisor)
    if "->" in inner:
        initial, final = inner.split("->")
        return partial(_replace_digit, initial=initial, final=final)
    return partial(_append, element=int(inner))


def main():
    input_path = Path(__file__).parent / "input.txt"
    with input_path.open("r") as f:
        buttons = f.read().split()
    ops = [_convert_op(button) for button in buttons]

    prev: set[int] = set([0])
    seen: set[int] = set([0])
    while True:
        curr: set[int] = set()
        for v in prev:
            for op in ops:
                res = op(v)
                if res not in seen:
                    seen.add(res)
                    curr.add(res)
        if not curr:
            break
        prev = curr
    print(sum(seen))


if __name__ == "__main__":
    main()
