nums = [9, -3, 4, 2, 13, 2, 0]
target = 13
D = dict()

for i in range(len(nums)):
    if target - nums[i] not in D:
        D[nums[i]] = i
    else:
        print(f"[{D[target-nums[i]]}, {i}]")
        break