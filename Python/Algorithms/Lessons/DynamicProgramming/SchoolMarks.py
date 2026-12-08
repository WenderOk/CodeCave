Na, Nw = map(int, input().split())

A = [int(p) for p in input().split()]
W = [int(p) for p in input().split()]

L = [[0]*(Nw+1) for _ in range(Na+1)]

for i in range(1, Na + 1):
    for j in range(1, Nw + 1):
        if A[i-1] == W[j-1]:
            L[i][j] = L[i-1][j-1] + 1
        else:
            L[i][j] = max(L[i-1][j], L[i][j-1])

print(L[-1][-1])

