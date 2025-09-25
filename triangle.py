#types of triangles by sides 

side1=float(input("Enter a side length1: "))
side2=float(input("Enter a side length2: "))
side3=float(input("Enter a side length3: "))

if side1==side2==side3: 
    print("it is an equilateral triangle")
elif side1==side2!=side3:
    print("it is an isosceles triangle")
elif side1!=side2==side3:
    print("it is an isosceles triangle ")
elif side1==side3!=side2:
    print("it is an isosceles triangle")
elif side1!=side2!=side3:
    print("it is a scalene triangle")