def fact(n):
    if n <= 1 :
        return 1
    else:
        return fact(n-1)*n
def fact2(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    return fact
n = int(input("Enter a number: "))
print("Factorial of", n, "is", fact(n))    
print("Factorial of", n, "is", fact2(n))