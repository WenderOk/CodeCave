N, k = map(int, input().split())

T = [[1]*(N+1) for _ in range(k)]

for j in range(1, N+1):
    T[1][j] = 1

for i in range(2, N + 1):
    for j in range(1, k + 1):
        if j > 1:
            T[i][j] += T[i][j-1]
        if i-j >= 1:
            T[i][j] += T[i-j][j]            
print(T[k][N])