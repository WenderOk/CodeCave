with open(r"C:\Users\TOP\source\repos\WenderRPO\CodeCave\Python\Algorithms\Lessons\Sorting\27-A.txt", "r") as f:
    N = f.readline()
    nums = [int(n) for n in f.readline()]

storage = [0]*N
for n in nums:
    storage[n % 3] = []

