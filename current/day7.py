"""
alright. plan.

save all the "is at"s for the end
construct graph with two types of nodes
- duo: knowing one = knowing the other
- trio: knowing two = knowing the last
for each is_at,
resolve recursively
"""
from collections import defaultdict
import numpy as np
import pprint
n = int(input())

locations = {}
duos = defaultdict(list)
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
        duos[tokens[0]].append([tokens[-1], get_xy(tokens[2]) * -1])
        duos[tokens[-1]].append([tokens[0], get_xy(tokens[2])])
    elif 'between' in line:
        # A is between B and C --> [B, A, C]
        trios[tokens[0]].append([tokens[3], tokens[0], tokens[5]])
        trios[tokens[3]].append([tokens[3], tokens[0], tokens[5]])
        trios[tokens[5]].append([tokens[5], tokens[0], tokens[3]])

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
    for duo in duos[x]:
        other, delta = duo
        locations[other] = locations[x] + delta
        process(other)
    for trio in trios[x]:
        # casework :(
        if trio[0] == x:
            if trio[1] in locations:
                locations[trio[2]] = 2*locations[trio[1]] - locations[x]
                process(trio[2])
            elif trio[2] in locations:
                locations[trio[1]] = (locations[trio[0]] + locations[trio[2]]) / 2
                process(trio[1])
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
            

given = list(locations.keys())
for x in given:
    process(x)

print(locations['SHOVEL'])
# pprint.pprint(locations, indent=4)