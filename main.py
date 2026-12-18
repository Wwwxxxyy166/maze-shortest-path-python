"""Maze shortest paths: bidirectional breadth-first search.

The input file (the only file in /input) holds one or more grid mazes
separated by exactly one empty line; each maze is R lines of C characters
from '#', '.', 'S', 'E' with exactly one S and one E. One answer line per
maze goes to /output/<id>.out: the length in steps of the shortest
4-directional S-to-E path, or -1 when there is none. argv[1]/argv[2] (or
INPUT_PATH/OUTPUT_PATH) override the paths for local runs.

Each maze is padded with a wall border so neighbour steps need no bounds
checks. The search grows the smaller of the two frontiers (from S and from
E) one whole level at a time and stops once the two frontier depths can no
longer beat the best meeting path found, which keeps it exact while
touching far fewer cells than a one-way search on open grids.
"""

import os
import sys


def shortest(block):
    lines = block.split(b"\n")
    width = len(lines[0]) + 2
    wall_row = b"#" * width
    grid = wall_row + b"".join(b"#" + line + b"#" for line in lines) + wall_row
    start = grid.index(83)  # 'S'
    goal = grid.index(69)  # 'E'
    size = len(grid)
    dist_s = [-1] * size
    dist_e = [-1] * size
    dist_s[start] = 0
    dist_e[goal] = 0
    front_s = [start]
    front_e = [goal]
    depth_s = 0
    depth_e = 0
    best = size + 1  # best meeting path so far; size+1 = none yet

    while front_s and front_e:
        if depth_s + depth_e >= best:
            break
        # Expand the smaller frontier by one level.
        if len(front_s) <= len(front_e):
            depth_s += 1
            nxt = []
            append = nxt.append
            for u in front_s:
                for v in (u - 1, u + 1, u - width, u + width):
                    if dist_s[v] < 0 and grid[v] != 35:  # not seen, not '#'
                        dist_s[v] = depth_s
                        append(v)
                        other = dist_e[v]
                        if other >= 0 and depth_s + other < best:
                            best = depth_s + other
            front_s = nxt
        else:
            depth_e += 1
            nxt = []
            append = nxt.append
            for u in front_e:
                for v in (u - 1, u + 1, u - width, u + width):
                    if dist_e[v] < 0 and grid[v] != 35:
                        dist_e[v] = depth_e
                        append(v)
                        other = dist_s[v]
                        if other >= 0 and depth_e + other < best:
                            best = depth_e + other
            front_e = nxt
    return best if best <= size else -1


def run(data):
    data = data.strip(b"\n")
    if not data:
        return b""
    answers = [str(shortest(block)) for block in data.split(b"\n\n")]
    return ("\n".join(answers) + "\n").encode()


def main():
    in_path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("INPUT_PATH")
    out_path = sys.argv[2] if len(sys.argv) > 2 else os.environ.get("OUTPUT_PATH")
    if not in_path:
        names = os.listdir("/input")
        in_path = os.path.join("/input", names[0])
        if not out_path:
            stem = names[0][:-3] if names[0].endswith(".in") else names[0]
            out_path = os.path.join("/output", stem + ".out")
    with open(in_path, "rb") as f:
        result = run(f.read())
    if out_path:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(result)


if __name__ == "__main__":
    main()
