p = int(input("Enter principle amount : "))
r = int(input("Enter interest rate : "))
y = int(input("Enter number of year : "))

si = p * r * y / 100
Total = p + si
print("Simple Interest : ", si)
print("Total Amout : ", Total)