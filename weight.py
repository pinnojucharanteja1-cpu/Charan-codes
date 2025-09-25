#weight categories

weight=float(input("Enter your weight: "))
if weight<50:
    print("UNDER WEIGHT")
elif 50<weight<80:
    print("NORMAL WEIGHT")
elif weight>80:
    print("OVER WEIGHT")