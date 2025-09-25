#marks and grading
marks=int(input("Enter your marks "))
if marks<35:
    print("Fail")
elif 35<=marks<=59:
    print("Pass")
elif 60<=marks<=84:
    print("First class")
elif 85<=marks<=100:
    print("Distinction")