# O(n^4) lmao. took like 20 seconds but it was the easy soln

n = int(input())
board = []
for i in range(n):
    board.append(input())

total=0
for a in range(n):
    for b in range(n):
        for c in range(n):
            for d in range(n):
                if (a, b) == (c, d):
                    continue
                if '.' in [board[a][b], board[c][d]]:
                    continue

                cx = (a+c)/2
                cy = (b+d)/2
                dx = cx - a
                dy = cy - b

                px = cx + dy
                py = cy - dx

                qx = cx - dy
                qy = cy + dx

                if (px != int(px) or py != int(py)):
                    continue

                (px, py, qx, qy) = int(px), int(py), int(qx), int(qy)

                def out(x):
                    return x < 0 or x >= n
                if any(out(x) for x in [px, py, qx, qy]):
                    continue

                if '.' in [board[px][py], board[qx][qy]]:
                    continue
                # print(a, b, c, d, px, py, qx, qy)
                total += 1

print(total//4)