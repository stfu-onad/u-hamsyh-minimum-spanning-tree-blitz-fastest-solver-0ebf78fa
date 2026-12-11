# Minimum Spanning Tree Blitz: Fastest Solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/stfu-onad/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/stfu-onad/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast, exact MST solver in Python 3.13 (standard library only).

`main.py` reads one undirected weighted graph from `/input/<id>.in` and
writes the total weight of a minimum spanning tree — or `-1` when the
graph is not connected — to `/output/<id>.out`.

Method: Kruskal's algorithm (sort edges by weight, union-find with
iterative path halving and union by size). Exact Python integers
throughout: weights run to 2^62 - 1 and answers pass 2^63.

Local evidence: 7/7 kit examples pass the house scorer (100/100), 37/37
random and edge-case graphs match an independent Prim implementation,
and a max-size graph (50,000 vertices, 100,000 edges) solves in 0.34 s
against hidden-test caps of 1.05–1.28 s.
