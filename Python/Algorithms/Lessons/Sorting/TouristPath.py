L, N = 10, 3
marks = [(1, 5), (7, 9), (2, 5)]
    
visited = [0] * L

for a, b in marks:
    visited[a:b] = [1] * (b - a)

unvis_len = visited.count(0)

print(unvis_len)

