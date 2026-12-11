"""
13
1-2,6
3-2,4,8
5-4,10
7-2,8,6,12
9-4,8,14,10
11-6,12,16
13-8,14,12,18
15-10,14,20
17-12,16,18,22
19-14,18,20,24
21-16,22
23-18,22,24
25-20,24
"""

import math
from collections import defaultdict
m = int(input())

adj = defaultdict(list)

for _ in range(m):
    first, tmp = input().split('-')
    others = tmp.split(',')
    for o in others:
        first = int(first)
        o = int(o)
        adj[first].append(o)
        adj[o].append(first)

n = int(math.sqrt(len(adj)))

# find corner
corner = None
for id, neighbors in adj.items():
    if len(neighbors) == 2:
        corner = id
        break

print(f'corner = {corner}')

def topX(x):
    global corner
    curr = corner
    vis = set()
    for _ in range(x):
        # print(f'curr = {curr}')
        vis.add(curr)
        def getnext():
            for next in adj[curr]:
                if next in vis:
                    continue
                if len(adj[next]) == 4:
                    continue
                return next
            assert(False)

        curr = getnext()
    return curr

def getThing(x, y):
    curr = topX(x)
    vis = set()

    # if y == 0 or y == n-1:

    walls = set()
    for next in adj[curr]:
        if len(adj[next]) != 4:
            walls.add(next)

    for _ in range(y):
        next = None
        vis.add(curr)

        # find next
        for next in adj[curr]:
            if next not in walls and next not in vis:
                break
        assert(next is not None)

        curr = next

        # print(f'adj[{curr}] = {adj[curr]}, walls = {walls}')
        # mark walls
        for next in adj[curr]:
            for nextnext in adj[next]:
                if nextnext in walls:
                    walls.add(next)
        # print(f'curr = {curr}, walls = {walls}')
    return curr

# for x in range(n):
#     for y in range(n):
#         print(getThing(x, y), end=' ')
#     print()

def find(x):
    for i in range(1,n-1):
        for j in range(n):
            if getThing(i, j) == x:
                return i, j
    return None

print(find(1), find(2), find(3), find(2026))
# ayyy cheesed it lol