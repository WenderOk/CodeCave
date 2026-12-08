W = int(input())
P = [int(p) for p in input().split()]

T = [[1]*(W+1) for p in range(len(P))]
for i in range(1, len(P)):
    for w in range(1, W+1):
        if w < P[i]:
            T[i][w] = T[i-1][w]
        else:
            T[i][w] = T[i-1][w] + T[i][w-P[i]]
# print(T, sep="\n")
print(T[-1][-1])