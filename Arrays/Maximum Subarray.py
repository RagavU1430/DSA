#Max Sub Array
nums = [3, -2, 5]
best = nums[0]
for i in range(len(nums)):
    total = 0
    for j in range(i, len(nums)):
        total += nums[j]          
        if total > best:
            best = total
print(best)                        