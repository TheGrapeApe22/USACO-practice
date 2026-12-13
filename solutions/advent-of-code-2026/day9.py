UNKNOWN = 0
PIPE = 1
BLOCKED = 2

letters = {
    '#': [BLOCKED] * 4,
    '|': [PIPE, BLOCKED, PIPE, BLOCKED],
    '-': [BLOCKED, PIPE, BLOCKED, PIPE],
    'F': [BLOCKED, PIPE, PIPE, BLOCKED],
    '7': [BLOCKED, BLOCKED, PIPE, PIPE],
    'L': [PIPE, PIPE, BLOCKED, BLOCKED],
    'J': [PIPE, BLOCKED, BLOCKED, PIPE],
}
deltas = [[-1, 0], [0, 1], [1, 0], [0, -1]]

costs = {
    '#': 0,
    '.': 0,
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

n = int(input())
board = [list(input()) for i in range(n)]
status = [[[UNKNOWN, UNKNOWN, UNKNOWN, UNKNOWN] for i in range(n)] for j in range(n)]

par = {}
def get_parent(x):
    if x not in par:
        par[x] = x
    
    if par[x] == x:
        return x
    
    par[x] = get_parent(par[x])
    return par[x]
def union(x, y):
    par[get_parent(x)] = get_parent(y)

def disp(mat, show_par=False):
    assert(len(mat) == len(mat[0]))
    for row in range(len(mat)):
        for col in range(len(mat)):
            print(get_parent((row, col)) if show_par else mat[row][col], end='')
        print()

# def printAll():
#     disp(board)
#     disp(status)
#     disp(board, show_par=True)
#     print()

def is_out(i):
    return i < 0 or i >= n

processed = set()
def process(row, col):
    if (row, col) in processed:
        return

    # printAll()

    # discover
    if board[row][col] == '.':
        # fill in if enough info
        numPipes = sum(x == PIPE for x in status[row][col])
        if numPipes >= 2:
            for i in range(4):
                if status[row][col][i] != PIPE:
                    status[row][col][i] = BLOCKED
        numBlocked = sum(x == BLOCKED for x in status[row][col])
        if numBlocked >= 2:
            for i in range(4):
                if status[row][col][i] != BLOCKED:
                    status[row][col][i] = PIPE

        # find matching letter
        for char, letter in letters.items():
            matches = 0
            for i in range(4):
                if status[row][col][i] == letter[i]:
                    matches+=1
            if matches == 4:
                board[row][col] = char
    if board[row][col] != '.':
        status[row][col] = letters[board[row][col]].copy()

    # update neighbors
    for i in range(4):
        nr = row + deltas[i][0]
        nc = col + deltas[i][1]
        if is_out(nr) or is_out(nc):
            continue

        if board[row][col] != '.':
            processed.add((row, col))
            status[nr][nc][(i+2)%4] = status[row][col][i]
            
            # connect
            if status[row][col][i] == PIPE and board[nr][nc] != '.':
                union((row, col), (nr, nc))
            
            process(nr, nc)
        else:
            # if check two dots are adjacent and connected to the same thing
            def getNeighborParent(my_row, my_col):
                assert(board[my_row][my_col] == '.')
                out = None
                for i in range(4):
                    my_nr = my_row + deltas[i][0]
                    my_nc = my_col + deltas[i][1]
                    if is_out(my_nr) or is_out(my_nc):
                        continue

                    if status[my_nr][my_nc][(i+2)%4] == PIPE:
                        out = (my_nr, my_nc)
                        assert(board[my_nr][my_nc] != '.')
                return get_parent(out) if out else None
            
            if board[nr][nc] == '.':
                a = getNeighborParent(row, col)
                b = getNeighborParent(nr, nc)
                if a == None or b == None or a != b:
                    continue
                # a == b
                if status[row][col][i] != BLOCKED:
                    status[row][col][i] = BLOCKED
                    process(row, col)
                if status[nr][nc][(i+2)%4] != BLOCKED:
                    status[nr][nc][(i+2)%4] = BLOCKED
                    process(nr, nc)

for i in range(n):
    for j in range(n):
        if i == 0:
            status[i][j][0] = BLOCKED
        if i == n-1:
            status[i][j][2] = BLOCKED
        if j == 0:
            status[i][j][3] = BLOCKED
        if j == n-1:
            status[i][j][1] = BLOCKED

# lmao cheesed it
for _ in range(5):
    for i in range(n):
        for j in range(n):
            process(i, j)

disp(board)

total_cost = 0
for i in range(n):
    for j in range(n):
        total_cost += costs[board[i][j]] * (1 + i + j * 1000)
print(total_cost)