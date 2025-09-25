n=int(input("Enter a number: "))
pal = n
rev=0

while n>0:
    r=n%10
    rev=rev*10+r
    n=n//10

if rev==pal:
    print("It is palindrome")
else:
    print("not a palindrome")