#program off two numbers with assignment operators

num1=float(input("Enter a value: "))
operation=input("Enter operation(+,-,*,/)")
num2=float(input("Enter a value: "))

if operation=="+" :
    result=(num1 + num2)
elif operation=="-" :
    result=(num1 - num2)
elif operation=="*" :
    result=(num1 * num2)
elif operation=="/" :
    result=(num1 / num2)
print(result)