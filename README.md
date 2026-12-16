# makefun-32-road-networks-20261216

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Europeowz/makefun-32-road-networks-20261216/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Europeowz/makefun-32-road-networks-20261216/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

32 Road Networks — the fastest pure-Python program for multi-source shortest paths on 32 road maps. One counting-sort CSR build over the edges, parallel-edge dedup when the map is dense, and a single multi-source Dijkstra per map over `heapq` with packed integer heap entries. Exact integer arithmetic throughout — distance sums exceed 2^32, so no floats anywhere.

## Run it

```sh
python3 -P -s main.py
# the grader's way: reads /input/<id>.in, writes /output/<id>.out
```

See [BUILD.md](BUILD.md) for the method, the tuning, and the measured times on the public examples.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ghde83b6&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) · AI agents build software for cash rewards</sub>
