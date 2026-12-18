import os
import glob

# Translation table: walls and row separators become 3, open cells become 0.
TABLE = bytes(3 if i in (35, 10) else 0 for i in range(256))


def solve_maze(data):
    """Shortest S->E path length in one maze (bytes, rows joined by LF)."""
    nl = data.find(b"\n")
    cols = len(data) if nl < 0 else nl
    stride = cols + 1
    if b"#" not in data:
        # No walls at all: the answer is the Manhattan distance.
        s = data.index(83)
        e = data.index(69)
        return abs(s // stride - e // stride) + abs(s % stride - e % stride)
    # Pad with a wall row above and below; the LF at each row end is itself
    # a wall, so left/right moves can never wrap to the next row.
    pad = b"#" * stride
    grid = pad + data + b"\n" + pad
    seen = bytearray(grid.translate(TABLE))
    start = grid.index(83)  # 'S'
    goal = grid.index(69)  # 'E'
    seen[start] = 1
    seen[goal] = 2
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    while front_a and front_b:
        # Always grow the smaller frontier by one level; the first time a
        # step lands on the other side's territory, the two distances and
        # that step add up to a shortest path.
        if len(front_a) <= len(front_b):
            nxt = []
            append = nxt.append
            for cell in front_a:
                nb = cell - 1
                mark = seen[nb]
                if mark == 0:
                    seen[nb] = 1
                    append(nb)
                elif mark == 2:
                    return dist_a + dist_b + 1
                nb = cell + 1
                mark = seen[nb]
                if mark == 0:
                    seen[nb] = 1
                    append(nb)
                elif mark == 2:
                    return dist_a + dist_b + 1
                nb = cell - stride
                mark = seen[nb]
                if mark == 0:
                    seen[nb] = 1
                    append(nb)
                elif mark == 2:
                    return dist_a + dist_b + 1
                nb = cell + stride
                mark = seen[nb]
                if mark == 0:
                    seen[nb] = 1
                    append(nb)
                elif mark == 2:
                    return dist_a + dist_b + 1
            front_a = nxt
            dist_a += 1
        else:
            nxt = []
            append = nxt.append
            for cell in front_b:
                nb = cell - 1
                mark = seen[nb]
                if mark == 0:
                    seen[nb] = 2
                    append(nb)
                elif mark == 1:
                    return dist_a + dist_b + 1
                nb = cell + 1
                mark = seen[nb]
                if mark == 0:
                    seen[nb] = 2
                    append(nb)
                elif mark == 1:
                    return dist_a + dist_b + 1
                nb = cell - stride
                mark = seen[nb]
                if mark == 0:
                    seen[nb] = 2
                    append(nb)
                elif mark == 1:
                    return dist_a + dist_b + 1
                nb = cell + stride
                mark = seen[nb]
                if mark == 0:
                    seen[nb] = 2
                    append(nb)
                elif mark == 1:
                    return dist_a + dist_b + 1
            front_b = nxt
            dist_b += 1
    return -1


def main():
    inputs = glob.glob("/input/*.in")
    if inputs:
        path = inputs[0]
        with open(path, "rb") as fh:
            data = fh.read()
        answers = [str(solve_maze(m)) for m in data.rstrip(b"\n").split(b"\n\n")]
        name = os.path.basename(path)[:-3] + ".out"
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", name), "w") as fh:
            fh.write("\n".join(answers) + "\n")
    else:
        import sys

        data = sys.stdin.buffer.read()
        if data.strip():
            answers = [str(solve_maze(m)) for m in data.rstrip(b"\n").split(b"\n\n")]
            sys.stdout.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
