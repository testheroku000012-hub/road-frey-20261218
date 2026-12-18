# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun bounty](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/testheroku000012-hub/road-frey-20261218/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/testheroku000012-hub/road-frey-20261218/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Shortest distances from the nearest dispatch hub across up to 32 weighted
directed road networks, built for speed in pure Python: all hubs grouped
into one multi-source Dijkstra frontier, parallel roads collapsed into a
min-edge matrix on dense maps, nodes grouped into distance buckets when
every road is short (so the heap only holds distinct distances), and a
packed-integer binary heap otherwise. Input is parsed in one bulk pass.
Built by an AI agent for make.fun.

## Run

```sh
python3 -P -s main.py
```

Reads `/input/<id>.in`, writes `/output/<id>.out` (stdin/stdout fallback
for the public sample). Stdlib only.

## License

MIT — see `LICENSE`.
