t = int(input())

total = 0
goal = ''
for _ in range(t):
    goal += input()

n = len(goal)
for max_size in range(1, n+1):
    soln = '_' * max_size
    bad = False
    for i in range(n):
        if goal[i] == '?':
            continue
        j = i % max_size
        if soln[j] == '_':
            soln = soln[:j] + goal[i] + soln[j+1:]
        elif soln[j] != goal[i]:
            bad = True
            continue

    if bad:
        continue
    total += len(soln)
    break

print(total)