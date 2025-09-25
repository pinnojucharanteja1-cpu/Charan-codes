#multiple exceptions
try:
    num=int("abc")
    result=10/num
except ValueError:
    print("Num is invalid number")
except ZeroDivisionError:
    print("10 cannot divide by zero")
finally:
    print("Done")