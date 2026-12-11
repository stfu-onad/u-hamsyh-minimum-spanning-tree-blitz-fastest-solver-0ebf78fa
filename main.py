"""Minimum Spanning Tree Blitz: fastest solver.

Reads one undirected weighted graph from /input/<id>.in (the only file in
/input) and writes the total weight of a minimum spanning tree, or -1 when
the graph is not connected, to /output/<id>.out.

Method: Kruskal's algorithm — sort the edges by weight, then union-find.
Exact Python integers throughout (weights run to 2**62 - 1 and answers
pass 2**63, so no floats anywhere). The find is iterative with path
halving and union by size, so a long chain never recurses.
"""

import os


def solve() -> None:
    input_dir = os.environ.get("INPUT_DIR", "/input")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    in_path = os.environ.get("INPUT_FILE")
    if in_path is None:
        names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
        names.sort()
        in_path = os.path.join(input_dir, names[0])
    with open(in_path, "rb") as f:
        data = f.read().split()
    nums = list(map(int, data))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    if n == 1:
        answer = 0
    else:
        edges = []
        append = edges.append
        idx = 2
        for _ in range(m):
            u = nums[idx]
            v = nums[idx + 1]
            w = nums[idx + 2]
            idx += 3
            if u != v:
                append((w, u, v))
        edges.sort()
        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            ru = find(u)
            rv = find(v)
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1
    os.makedirs(output_dir, exist_ok=True)
    base = os.path.basename(in_path)
    stem = base[:-3] if base.endswith(".in") else base
    out_path = os.path.join(output_dir, stem + ".out")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    solve()
