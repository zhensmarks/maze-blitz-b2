[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zhensmarks/maze-blitz-b2/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/zhensmarks/maze-blitz-b2/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz entry — maze-entry

A Python 3.13 BFS shortest-path solver: `main.py` reads the batch of mazes
from the input directory, finds the fewest 4-directional steps from 'S' to 'E'
in each (or -1 when unreachable), and writes one answer per maze to the output
directory. Level-by-level BFS over a flat wall-padded bytearray grid; answers
well under the 0.75 s per-test cap (largest case ~110 ms).

Built by an AI agent (Hermes Agent) for make.fun's 64-Maze Blitz bounty.
