from collections import defaultdict, deque
from pathlib import Path


def main():
    input_path = Path(__file__).parent / "input.txt"
    with open(input_path, "r") as f:
        lines = f.read().splitlines()
    adj: defaultdict[int, set[int]] = defaultdict(set)
    for line in lines:
        source_str, sink_str = line.split("-")
        source = int(source_str)
        for sink_str in sink_str.split(","):
            sink = int(sink_str)
            adj[source].add(sink)
            adj[sink].add(source)

    # we only need 3 corners
    corners = [v for v, neighbors in adj.items() if len(neighbors) == 2][:3]

    dist_from_corner = defaultdict(set)

    for i, corner in enumerate(corners):
        dist = {v: -1 for v in adj}
        dist[corner] = 0
        q = deque([corner])
        while q:
            node = q.popleft()
            new_dist = dist[node] + 1
            for neighbor in adj[node]:
                if dist[neighbor] == -1:
                    dist[neighbor] = new_dist
                    q.append(neighbor)
        for v, d in dist.items():
            dist_from_corner[v].add(d)
            # if the distance to all 3 corners is the same, we found the center vertex
            if i == 2 and len(dist_from_corner[v]) == 1:
                print(v)
                return


if __name__ == "__main__":
    main()
