nums = [2,3,-2,4]
curr_max = nums[0]
curr_min = nums[0]
ans = nums[0]

for num in nums[1:]:
    if num < 0:
        curr_max, curr_min = curr_min, curr_max
    
    curr_max = max(num, curr_max * num)
    curr_min = min(num, curr_min * num)
    ans = max(ans, curr_max)
    
print("Maximum Product is : ", ans)