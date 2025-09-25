#checking that the year is leap year 

year=int(input("Enter a year: "))

if year%4==0:
    print("Yes it is a leap year")
else:
    print("Its not a leap year")