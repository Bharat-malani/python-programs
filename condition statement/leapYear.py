yr = int(input("Enter total number of days in the year : "))

if (yr % 4 == 0 and yr % 100 != 0) or (yr % 4 == 0):
    print(f"{yr} is a Leap Year")
else:
    print(f"{yr} is Not a Leap Year")