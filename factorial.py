#the function should remain the factorial of n

n1=int(input("Enter a number: "))
def factorial(n):
    result=1
    for i in range(1,n+1):
        result*=i
    return result
print(factorial(n1))