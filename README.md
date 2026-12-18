# Road Networks — Fastest Python Shortest Paths

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/nastavnikaleksandar/makefun-road-networks-fastest-python/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/nastavnikaleksandar/makefun-road-networks-fastest-python/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

A Python 3.13 solution for directed, non-negative weighted road networks. It uses multi-source Dijkstra with compact adjacency arrays built using counting-sort offsets and packed integer distance/node heap keys. The implementation uses only the Python standard library.

## Run

The make.fun runner reads the input file from the `MAKEFUN_INPUT_DIR` environment variable (default `/input`) and writes the matching output file to `MAKEFUN_OUTPUT_DIR` (default `/output`).

Run the test suite locally with:

```bash
python3.13 -m pytest -q
```

## Competition

This repository is an entry for the [make.fun Road Networks: Fastest Python Shortest Paths bounty](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5).
