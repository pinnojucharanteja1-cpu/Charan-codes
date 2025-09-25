#arthimetic operators

num1=float(input("Enter a number: "))
operation=input("Enter operations(=,-,/,*,//,%,**)")
num2=float(input("Enter a number: "))

if operation=="+":
    result=num1+num2
elif operation=="-":
    result=num1-num2
elif operation=="*":
    result=num1*num2
elif operation=="/":
    result=num1/num2
elif operation=="//":
    result=num1//num2
elif operation=="%":
    result=num1%num2
elif operation=="**":
    result=num1**num2
else:
    result("invalid operation")
print(result)
     