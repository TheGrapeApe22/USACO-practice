"""
alright. plan.

save all the "is at"s for the end
construct graph with two types of nodes
- duo: knowing one = knowing the other
- trio: knowing two = knowing the last
for each is_at,
resolve recursively


part 2: WOWWW i also have to do a search on the differences (duos) because wowhadfsjhaskljdfh
cool problem.

4
A is at 0,0
B is between A and C
C is between B and D
B is -2,0 from D
"""
from collections import defaultdict
import numpy as np
import pprint
n = int(input())

locations = {}
duos = defaultdict(dict)
trios = defaultdict(list)


def get_xy(token):
    return np.array([int(x) for x in token.split(',')])

for _ in range(n):
    line = input()
    tokens = line.split()
    if 'is at' in line:
        locations[tokens[0]] = get_xy(tokens[-1])
    elif 'from' in line:
        # B is +17,-161 from A --> B: [A, [-17, 161]]
        # duos[A][B] = A - B
        duos[tokens[0]][tokens[-1]] = get_xy(tokens[2])
        duos[tokens[-1]][tokens[0]] = get_xy(tokens[2]) * -1
    elif 'between' in line:
        # A is between B and C --> [B, A, C] or [C, A, B]
        trios[tokens[0]].append([tokens[3], tokens[0], tokens[5]])
        trios[tokens[3]].append([tokens[3], tokens[0], tokens[5]])
        trios[tokens[5]].append([tokens[5], tokens[0], tokens[3]])


processed_diffs = set()
def process_diff(a, b):
    if (a, b) in processed_diffs:
        return
    processed_diffs.add((a, b))
    
    # print(duos[a][b])
    # print(a, b)
    
    duos[b][a] = -duos[a][b]
    # for all other pairs containing a
    for c in list(duos[a].keys()):
        if c == b:
            continue
        # b-c = b-a + a-c
        duos[b][c] = duos[b][a] + duos[a][c]
        process_diff(b, c)

    for trio in list(trios[a]):
        if a == trio[0]:
            if b == trio[1]:
                c = trio[2]
                # a b c
                duos[c][b] = duos[b][a]
                duos[c][a] = duos[b][a] * 2
                process_diff(c, b)
                process_diff(c, a)
            elif b == trio[2]:
                c = trio[1]
                # a c b
                duos[c][a] = duos[b][a] / 2
                duos[b][c] = duos[b][a] / 2
                process_diff(c, a)
                process_diff(b, c)
        elif a == trio[1]:
            if b == trio[0]:
                c = trio[2]
                # b a c
                duos[c][b] = duos[a][b] * 2
                duos[c][a] = duos[a][b]
                process_diff(c, b)
                process_diff(c, a)
            elif b == trio[2]:
                c = trio[0]
                # c a b
                duos[b][c] = duos[b][a] * 2
                duos[a][c] = duos[b][a]
                process_diff(b, c)
                process_diff(a, c)

    process_diff(b, a)

for a in list(duos.keys()):
    for b in list(duos[a]):
        process_diff(a, b)

# print(locations)
# print(duos)
# print(trios)

processed = set()

def process(x):
    if x in processed:
        return
    
    # print(f'processing {x} at {locations[x]}')
    # pprint.pprint(locations, indent=4)

    processed.add(x)
    for other in duos[x].keys():
        # delta = X - other
        locations[other] = locations[x] - duos[x][other]
        process(other)
    for trio in trios[x]:
        # casework :(
        if trio[0] == x:
            if trio[1] in locations:
                locations[trio[2]] = 2*locations[trio[1]] - locations[x]
                process(trio[2])
                return
            elif trio[2] in locations:
                locations[trio[1]] = (locations[trio[0]] + locations[trio[2]]) / 2
                process(trio[1])
                return
        elif trio[1] == x:
            known = None
            unknown = None
            if trio[0] in locations:
                known = trio[0]
                unknown = trio[2]
            elif trio[2] in locations:
                known = trio[2]
                unknown = trio[0]
            
            if known is not None:
                locations[unknown] = 2*locations[x] - locations[known]
                process(unknown)
                return
        # print(x, trio)

# print(trios)            

given = list(locations.keys())
for x in given:
    process(x)

print(locations['X'] if 'X' in locations else 'no X found')

pprint.pprint(locations, indent=4)