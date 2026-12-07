from functools import partial
from pathlib import Path
from typing import Callable


def _to_oct(val: int) -> int:
    tmp = int(oct(val)[2:])
    return tmp


def _bksp(val: int) -> int:
    return val // 10


def _mult(val: int, multiplier: int) -> int:
    tmp = val * multiplier
    return tmp


def _div(val: int, divisor: int) -> int:
    return val // divisor


def _replace_digit(val: int, initial: str, final: str) -> int:
    tmp = int(str(val).replace(initial, final))
    return tmp


def _append(val: int, element: int) -> int:
    tmp = val * 10 + element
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
    for _ in range(3):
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
