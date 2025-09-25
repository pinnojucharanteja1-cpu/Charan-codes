#handling zero division error 
try:
 x=190/0
except ZeroDivisionError:
 print("x cannot divided by zero")
finally:
 print("program ended")