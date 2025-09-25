#write a function that the largest of three (a,b,c)
n1=int(input("Enter a first number"))
n2=int(input("Enter a second number"))
n3=int(input("Enter a third number"))
def largest_of_three(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c
print(largest_of_three(n1,n2,n3))