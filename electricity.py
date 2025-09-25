#Electricity units consumed=
units = int(input("Enter your electricity units: "))

if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = units * 7
elif units>200:
    bill = units * 10

print("Your bill is:", bill)
