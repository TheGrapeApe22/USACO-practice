thing = 'mrsnwqfb'
n = len(thing)

# for i in range(100):
#     thing += thing[i:2*i+1][::-1]
# print(thing[1630:1630+16])

# min n such that n(n+1)/2 >= j
def minN(j):
    low = 0
    high = 1e14
    while low<high:
        mid = (low+high)//2
        if mid*(mid+1)//2 >= j:
            high = mid
        else:
            low = mid+1
    return int(low)

# simplify recursively
def solve(i):
    if i < n:
        return i

    j = i - n + 1
    f = minN(j)

    return solve(f - j + f*(f+1)//2 - 1)

# print(' '.join([str(x%10) for x in range(20)]))
# print(' '.join([str(solve(x)) for x in range(20)]))

start = 100000000000000 + 1631
length = 16

print(''.join([thing[int(solve(x))] for x in range(start-1, start+length-1)]))