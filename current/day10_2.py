boards = [[]]

with open('input.txt') as f:
    for line in f.readlines():
        line = line.strip()
        if not line:
            boards.append([])
        else:
            boards[-1].append(line)

for board in boards:
    n = len(board)
    m = len(board[0])

    dr = [0, 1, 0, -1]
    dc = [1, 0, -1, 0]

    def is_out(i, j):
        return i < 0 or j < 0 or i >= n or j >= m

    init_board_state = []
    for i in range(n):
        for j in range(m):
            if board[i][j] == '@':
                init_board_state.append((i, j))
    #init_board_state = sorted(init_board_state)
    #print(init_board_state)
    
    board_states = set(tuple(sorted(init_board_state)))
    for i in range(100):
        new_board_states = set()
        for board_state in new_board_states:
            new_board_state = []
            for old_loc in board_state:
                for i in range(4):
                    nr = old_loc[0] + dr[i]
                    nc = old_loc[1] + dc[i]
                    if board[nr][nc] == '#':
                        new_board_state.append(old_loc)
                    else:
                        new_board_state.append((nr, nc))
            new_board_states.add(sorted(new_board_state))
        board_states = new_board_states
        # check if soln found



