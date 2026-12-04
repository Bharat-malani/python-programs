num = int(input("Enter a number : "))

if num <=1:
    is_prime = False
    
else:
    is_prime = True
    for i in range(2,num):
        if num % i == 0:
            is_prime = False
            break
        
if(is_prime):
    print("Its a prime no")
else:
    print("Its not a prime no")

