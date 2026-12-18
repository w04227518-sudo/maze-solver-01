# maze-solver-01

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/w04227518-sudo/maze-solver-01/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/w04227518-sudo/maze-solver-01/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Fast bidirectional breadth-first search for grid mazes in Python 3.13. Each test file holds several mazes separated by a blank line; the program writes one shortest-path length (or -1) per maze.

Design notes:

- The maze stays as raw bytes. The LF at each row end doubles as a wall, and one padded wall row above and below means neighbour checks need no bounds tests and can never wrap around an edge.
- A `bytes.translate` table turns walls and row separators into a marker in C speed, giving a flat `bytearray` of cell states.
- Search grows from both S and E, always expanding the smaller frontier one level at a time; the first step onto the other side's territory completes a shortest path.
- A maze with no walls at all is answered directly with the Manhattan distance.

## Run it

```sh
python3 main.py
```

It reads the single `/input/<id>.in` file and writes `/output/<id>.out`. With no `/input` file it falls back to standard input and output.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
