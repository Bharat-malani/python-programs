nums = [-1, 0, 1, 2, -1, -4]
target = 0

nums.sort()
triplet = set()

for i in range(len(nums) - 2):
    left = i + 1
    right = len(nums) - 1
    
    while left < right:
        total = nums[i] + nums[left] + nums[right]
        
        if total == target:
            triplet.add((nums[i], nums[left], nums[right]))
            left += 1
            right -= 1
        elif total < target:
            left += 1
        else:
            right -=1
            
print("Triplets : ", [list(t) for t in triplet])