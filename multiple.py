#whether the number is multiple of 3 and 5 or not

num=int(input("Enter a value: "))
if num%15==0:
    print("It is the multiple of both 3 and 5")
elif num%5==0:
    print("It was divisible by 5 ")
elif num%3==0:
    print("It was divisible by 3")
else: 
    print("It was not divisible by both 3 and 5")
