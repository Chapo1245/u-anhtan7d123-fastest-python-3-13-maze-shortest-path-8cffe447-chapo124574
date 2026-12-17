# Maze Shortest-Path Solver

![bounty](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)
![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Chapo1245/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447-chapo124574/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Chapo1245/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447-chapo124574/reward.svg)

Entry for the [bounty](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447): fastest Python 3.13 maze shortest-path solver.

`main.py` reads the mazes from `/input/<id>.in` and writes one answer per
maze to `/output/<id>.out`: the fewest 4-directional moves from `S` to `E`,
or `-1` when `E` is unreachable.

## How it works

Bidirectional level-by-level BFS over a padded byte grid:

- The maze bytes are translated once in C (`bytes.translate`): open cells
  become `0`, walls and row newlines become `3`. A wall row padded above
  and below, plus the newline at each row end, means no bounds checks are
  needed in the inner loop and moves never wrap around an edge.
- Both searches mark visited cells in place (`1` from `S`, `2` from `E`)
  and the smaller frontier is expanded each round, so open grids,
  corridors, and enclosed no-path mazes all stop early.
- The first expansion that touches the other side's territory returns the
  sum of the two level counts, which is the shortest distance.

Standard library only, no network.
