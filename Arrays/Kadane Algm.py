#Max in a sub array using kadane
nums = [1,2,3,4,5]
global_max = nums[0]
current_max = nums[0]
for i in range (1, len(nums)):
    current_max = max(nums[i], current_max+nums[i])
    global_max = max(current_max, global_max)
print(global_max)