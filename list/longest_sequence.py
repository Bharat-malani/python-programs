a = [100, 4, 200, 1, 3, 2]
num_set = set(a)
longest = 0

for num in num_set:
    if (num - 1) not in num_set:
        current_num = num
        current_strike = 1
        
        while (current_num + 1) in num_set:
            current_num += 1
            current_strike += 1
            
        longest = max(longest, current_strike)

print("Longest consecutive sequence is : ", longest)