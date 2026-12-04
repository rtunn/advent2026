from pathlib import Path


def main():
    input_path = Path(__file__).parent / "input.txt"
    with input_path.open("r") as f:
        forest = [row.replace("\n", "") for row in f.readlines()]
    m = len(forest)
    count = 0
    trees = {(i, j) for j in range(m) for i in range(m) if forest[i][j] == "#"}
    for anchor in trees:
        for curr in trees:
            # use <= for columns to avoid double-counting axis-aligned trees
            if curr == anchor or curr[0] < anchor[0] or curr[1] <= anchor[1]:
                continue
            tmp = curr
            vector = tmp[0] - anchor[0], tmp[1] - anchor[1]
            for _ in range(3):
                vector = vector[1], -vector[0]
                tmp = tmp[0] + vector[0], tmp[1] + vector[1]
                if tmp not in trees:
                    break
            if tmp == anchor:
                count += 1
    print(count)


if __name__ == "__main__":
    main()
