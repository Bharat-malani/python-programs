N = int(input("Enter a Number : "))
a, b = 0, 1
cnt = 0

if N <= 0:
    print("Please enter a valid number above 0")
else:
    print("Fibonacci series : ")
    while cnt <N:
        print(a,end=" ")
        c = a + b
        a = b
        b = c
        cnt += 1
   
