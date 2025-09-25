#num divisible by 3 and 5 using logical operators and operators

num=int(input("Enter a number: "))
if num%5==0 and num%3==0 :
   print("it is divisible by both 3 and 5")
elif num%5==0 and num%3!=0:
   print("") 