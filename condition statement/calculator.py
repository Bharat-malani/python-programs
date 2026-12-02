n1 = int(input("Enter first Number : "))
n2 = int(input("Enter second Number : "))
op = input("Enter operator (+,-,*,/) : ")

if op == '+':
    print("Addition = ", n1 + n2)
elif op == '-':
    print("Subtraction = ", n1 - n2)
elif op == '*':
    print("Multiplication = ", n1 * n2)
elif op == '/':
    print("Division = ", n1 / n2)
else:
    print("Please enter a valid operator")