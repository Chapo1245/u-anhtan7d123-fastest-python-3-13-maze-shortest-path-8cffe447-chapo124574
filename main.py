"""Fastest maze shortest-path solver.

Bidirectional level-by-level BFS over a padded byte grid. The maze bytes
are kept as-is: '#' walls and the newline at each row end both block
movement, and a wall row padded above and below stops vertical moves
off the edge, so no bounds checks are needed in the inner loop. The
smaller frontier is expanded each round; visited cells are marked in
place with 1 (from S) or 2 (from E), and the first time an expansion
touches the other side's territory the two level counts sum to the
shortest distance.
"""

# Open cells become 0 so the inner loop tests truthiness; walls and row
# newlines become 3, leaving 1 and 2 for the two visited marks.
_TABLE = bytes.maketrans(b".#\nSE", b"\x00\x03\x03\x00\x00")


def solve_one(block):
    if block[-1:] == b"\n":
        block = block[:-1]
    nl = block.find(b"\n")
    stride = (nl if nl >= 0 else len(block)) + 1
    pad = b"#" * stride
    start = block.find(b"S") + stride
    goal = block.find(b"E") + stride
    grid = bytearray((pad + block + pad).translate(_TABLE))
    grid[start] = 1
    grid[goal] = 2
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            dist_a += 1
            new = []
            append = new.append
            for cell in front_a:
                nb = cell - 1
                v = grid[nb]
                if not v:
                    grid[nb] = 1
                    append(nb)
                elif v == 2:
                    return dist_a + dist_b
                nb = cell + 1
                v = grid[nb]
                if not v:
                    grid[nb] = 1
                    append(nb)
                elif v == 2:
                    return dist_a + dist_b
                nb = cell - stride
                v = grid[nb]
                if not v:
                    grid[nb] = 1
                    append(nb)
                elif v == 2:
                    return dist_a + dist_b
                nb = cell + stride
                v = grid[nb]
                if not v:
                    grid[nb] = 1
                    append(nb)
                elif v == 2:
                    return dist_a + dist_b
            front_a = new
        else:
            dist_b += 1
            new = []
            append = new.append
            for cell in front_b:
                nb = cell - 1
                v = grid[nb]
                if not v:
                    grid[nb] = 2
                    append(nb)
                elif v == 1:
                    return dist_a + dist_b
                nb = cell + 1
                v = grid[nb]
                if not v:
                    grid[nb] = 2
                    append(nb)
                elif v == 1:
                    return dist_a + dist_b
                nb = cell - stride
                v = grid[nb]
                if not v:
                    grid[nb] = 2
                    append(nb)
                elif v == 1:
                    return dist_a + dist_b
                nb = cell + stride
                v = grid[nb]
                if not v:
                    grid[nb] = 2
                    append(nb)
                elif v == 1:
                    return dist_a + dist_b
            front_b = new
    return -1


def solve(data):
    answers = [str(solve_one(block)) for block in data.split(b"\n\n")]
    return "\n".join(answers) + "\n"


def main():
    import os

    name = ""
    for entry in os.listdir("/input"):
        if entry.endswith(".in"):
            name = entry
            break
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    result = solve(data)
    with open("/output/" + name[:-3] + ".out", "w") as fh:
        fh.write(result)


if __name__ == "__main__":
    main()
