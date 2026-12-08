M = [[1,2,3,4,5],
    [1,2,3,4,5],
    [1,2,3,4,5],
    [1,2,3,4,5],
    [1,2,3,4,5]]

N = len(M)

for i in range(N):
    for j in range(N):
        if i == 0 and j == 0:
            continue
        tmp = float('-inf')
        if i > 0:
            tmp = M[i-1][j]
        if j > 0:
            tmp = max(tmp, M[i][j-1])
        M[i][j] += tmp
if M[-1][-1] < 0:
    print("NO_WIN")
else:
    print(M[-1][-1])