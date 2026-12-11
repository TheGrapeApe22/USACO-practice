buttons = input().replace('[', '').replace(']', '').split()

n = len(buttons)

# perms = [[]]
# for i in range(n):
#     for j in range(n):
#         for k in range(n):
#             perms.append([buttons[i], buttons[j], buttons[k]])
# for i in range(n):
#     for j in range(n):
#         perms.append([buttons[i], buttons[j]])
# for i in range(n):
#     perms.append([buttons[i]])

def apply(x, b):
    if b[0] == '*':
        return int(x) * int(b[1:])
    if b[0] == '/':
        return int(x) // int(b[1:])
    if b == 'bksp':
        out = str(int(x))[:-1]
        if out == '':
            return '0'
        return out
    if '->' in b:
        b = b.split('->')
        return str(x).replace(b[0], b[1])
    if b == 'oct':
        if str(x) == '0':
            return 0
        x = int(x)
        out = ''
        while x > 0:
            out = str(x%8) + out
            x //= 8
        return out
    else:
        return str(x) + b

reached = set([0])
newStuff = ['cheese']
while len(newStuff) > 0:
    newStuff = []
    for x in reached:
        for b in buttons:
            y = int(apply(x, b))
            if y <= 9999 and y not in reached:
                newStuff.append(y)
    for x in newStuff:
        reached.add(x)

print(sum(reached))