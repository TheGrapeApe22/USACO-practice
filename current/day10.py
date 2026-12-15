from collections import deque

boards = [[]]

with open('input.txt') as f:
    for line in f.readlines():
        line = line.strip()
        if not line:
            boards.append([])
        else:
            boards[-1].append(line)

prod = 1

for board in boards:
    n = len(board)
    m = len(board[0])

    dr = [0, 1, 0, -1]
    dc = [1, 0, -1, 0]

    def is_out(i, j):
        return i < 0 or j < 0 or i >= n or j >= m

    vis = set()
    dist = [[100000 for j in range(m)] for i in range(n)]

    q = deque()

    for i in range(n):
        for j in range(m):
            if board[i][j] == '@':
                q.appendleft((i, j))
                dist[i][j] = 0

    while len(q) > 0:
        curr = q.pop()
        r, c = curr

        if board[r][c] == '#':
            continue
        if curr in vis:
            continue
        vis.add(curr)

        for i in range(4):
            nr, nc = r+dr[i], c+dc[i]
            if is_out(nr, nc):
                continue
            dist[nr][nc] = min(dist[nr][nc], dist[r][c] + 1)
            q.appendleft((nr, nc))

    # for row in dist:
    #     print(row)

    total = 0
    for i in range(n):
        for j in range(m):
            if board[i][j] == 'S':
                total += dist[i][j]

    prod *= total
print(prod)
