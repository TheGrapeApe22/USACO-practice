things = [[4, 27], [33, 9], [9, 36], [26, 18]]

for thing in things:
    thing[0] += 26
    thing[1] += 20

    tmp = thing[0]
    thing[0] = thing[1]
    thing[1] = tmp

print(things)