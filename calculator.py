#calculator
num1 = float(input("Enter number: "))
operation=input("Enter operations(/,*,-,+)")
num2 = float(input("Enter number: "))

#use of conditional statements
if operation=="+" :
    result = num1 + num2
elif operation=="-" :
    result = num1-num2
elif operation=="/" :
    result = num1/num2
elif operation=="*" :
    result= num1*num2
else:
    result("invalid operation")
print(result)