A = int(input("Enter first Number : "))
B = int(input("Enter second Number : "))

for i in range(min(A,B),0,-1):
    if A % i == 0 and B % i == 0:
        print("GCD is : ",i)
        break