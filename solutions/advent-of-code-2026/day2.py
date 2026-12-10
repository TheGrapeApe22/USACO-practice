thing = 'roygbv'

index = {}
for i in range(len(thing)):
    index[thing[i]] = i

thing2 = 'rvbgyo'
priority = {}
for i in range(len(thing2)):
    priority[thing2[i]] = i
def priorityfunc(x):
    return priority[x]

sum = 0
inp = input()

inp = ''.join(sorted(inp, key=priorityfunc))
print(inp)
for i in range(0, len(inp)):
    prev = 'r'
    if i > 0:
        prev = inp[i-1]

    pastPos = index[prev]
    currPos = index[inp[i]]

    dist = currPos - pastPos
    if dist <= 0:
        dist += len(thing)

    sum += dist

print(sum)