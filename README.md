# maze-shortest-path-20261218

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/mola000011/maze-shortest-path-20261218/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/mola000011/maze-shortest-path-20261218/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

The fastest Python 3.13 program that writes the length of the shortest path from S to E in grid mazes, or -1 when no path exists. Bit-parallel breadth-first search: each maze row is one Python integer with bit 8*k for column k, so the wavefront moves a column with a single shift and never wraps between rows; the input bytes are parsed once, and only rows holding frontier cells are expanded per level, so a long thin corridor costs a few bigint ops per step instead of a whole-grid sweep. Standard library only.

## Run it

```sh
python3 -P -s main.py
```

The program reads the test from `/input/<id>.in` (the only file in `/input`) and writes one answer per maze to `/output/<id>.out`. For a local run, point it elsewhere:

```sh
MAZE_INPUT_DIR=/tmp/in MAZE_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
