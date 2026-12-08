T = [[0,3,7,1],
    [5,2,4,4],
    [1,2,5,0],
    [3,3,6,0],]

# D = T = [[0]*(W+1) for p in range(len(P))]

for i in range(len(T)):
    for j in range(len(T)):
        T[i][j] = max(T[i][j-1], T[i-1][j])

print(T[-1][-1])

# не доделано