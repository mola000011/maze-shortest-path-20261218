"""Fastest Python 3.13 maze shortest-path solver.

Bit-parallel breadth-first search: every row of a maze is one Python
integer, bit 8*k standing for column k (one byte lane per cell, so a
shift by 8 moves the wavefront one column left or right with no wrap
between rows). The wavefront expands one level at a time with plain
integer ops, tracking only the rows that currently hold frontier cells,
so a long thin corridor costs a few bigint ops per step instead of a
whole-grid sweep per step. Standard library only.
"""

import os

# Translation table: '#' -> 0, every other byte -> 1. After translate,
# int.from_bytes(..., 'little') has bit 8*k set exactly when column k of
# the row is open ('.', 'S' or 'E').
_OPEN_TABLE = bytes(0 if c == 35 else 1 for c in range(256))


def _solve_maze(lines):
    """Shortest S->E path length in moves for one maze, or -1."""
    rows = len(lines)
    open_rows = [0] * rows
    sr = sc = er = ec = -1
    for r, line in enumerate(lines):
        open_rows[r] = int.from_bytes(line.translate(_OPEN_TABLE), 'little')
        j = line.find(b'S')
        if j >= 0:
            sr, sc = r, j
        j = line.find(b'E')
        if j >= 0:
            er, ec = r, j
    ebit = 1 << (8 * ec)
    sbit = 1 << (8 * sc)
    frontier = {sr: sbit}
    seen = [0] * rows
    seen[sr] = sbit
    dist = 0
    while frontier:
        if frontier.get(er, 0) & ebit:
            return dist
        # Only rows holding frontier cells, plus their neighbours, can
        # gain a cell this level: a row further away is unreachable in
        # one move. This keeps a serpentine corridor (thousands of
        # levels, a couple of live rows each) cheap, where sweeping
        # every row per level would blow the time cap.
        cand = set()
        for r in frontier:
            cand.add(r)
            if r:
                cand.add(r - 1)
            if r + 1 < rows:
                cand.add(r + 1)
        nxt = {}
        for r in cand:
            f = frontier.get(r, 0)
            up = frontier.get(r - 1, 0) if r else 0
            down = frontier.get(r + 1, 0) if r + 1 < rows else 0
            cells = (f | (f << 8) | (f >> 8) | up | down) & open_rows[r] & ~seen[r]
            if cells:
                nxt[r] = cells
                seen[r] |= cells
        if not nxt:
            return -1
        frontier = nxt
        dist += 1
    return -1


def main():
    in_dir = os.environ.get('MAZE_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAZE_OUTPUT_DIR', '/output')
    names = os.listdir(in_dir)
    in_path = os.path.join(in_dir, names[0])
    stem = os.path.splitext(names[0])[0]
    out_path = os.path.join(out_dir, stem + '.out')
    with open(in_path, 'rb') as fh:
        data = fh.read()
    data = data.replace(b'\r\n', b'\n')
    answers = []
    for block in data.split(b'\n\n'):
        lines = block.split(b'\n')
        if lines and lines[-1] == b'':
            lines.pop()
        if not lines:
            continue
        answers.append(str(_solve_maze(lines)))
    with open(out_path, 'wb') as fh:
        fh.write(('\n'.join(answers) + '\n').encode('ascii'))


if __name__ == '__main__':
    main()
