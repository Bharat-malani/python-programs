nums = [1, 4, 20, 3, 10, 5]
target = 33

left = 0
curr_sum = 0

for right in range(len(nums)):
    curr_sum += nums[right]
    
    while curr_sum > target and left < right:
        curr_sum -= nums[left]
        left += 1
    
    if curr_sum == target:
        print("Sub Array found : ", nums[left : right + 1])
        break

else:
    print("No sub Array Found!")