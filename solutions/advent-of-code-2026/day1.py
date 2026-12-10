from collections import defaultdict
freq = defaultdict(int)
for i in range(int(input())):
    x = int(input())
    freq[x]+=1

freqs = sorted([(val,key) for key,val in freq.items()])
print(freqs[1][1]*freqs[2][1]*freqs[0][1])
