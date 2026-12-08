W = int(input())
P = [int(p) for p in input().split()]

T = [[0]*(W+1) for p in range(len(P))]
for w in range(1, W+1):
    T[0][w] = P[0] if P[0] <= w else 0
for i in range(1, len(P)):
    for w in range(1, W+1):
        if w < P[i]:
            T[i][w] = T[i-1][w]
        else:
            T[i][w] = max(T[i-1][w], P[i]+T[i-1][w-P[i]])
# print(T, sep="\n")
print(T[-1][-1])
