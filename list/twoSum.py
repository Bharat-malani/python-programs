nums = [-1, 0, 1, 2, -1, -4]
target = 0

nums.sort()
two = set()

left = 0
right = len(nums) - 1
    
while left < right:
    total = nums[left] + nums[right]
        
    if total == target:
        two.add((nums[left], nums[right]))
        left += 1
        right -= 1
    elif total < target:
        left += 1
    else:
        right -= 1
        
print("Two sum : ", [list(t) for t in two])