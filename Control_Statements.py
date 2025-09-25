#Conditional Statements:

#1.The IF statement
score = 95
if score > 90:
  print("Excellent! you,ve earned an A.")

#2.The IF-ELSE Statement
num = 17
if num%2 == 0:
  print(f"{num} is an even number.")
else:
  print(f"{num} is an odd number.\n")

# 3. The IF-ELIF-ELSE Statement(chainned condition)
score = 78
if score > 90:
  grade = "A"
elif score > 80:
  grade = "B"
elif score > 70:
  grade = "C"
elif score > 60:
  grade = "D"
else:
  grade = "F"

print("The IF-ELIF-ELSE Statement")
print(f"A score of {score} gets a grade of {grade}.")   #f-string or formatted string
print(f"A score of "+str(score)+" gets a grade of "+grade+".\n")

##4.Nested IF-ELSE statements
num = int(input("Enter a value:"))
if num > 0:
  if num > 25:
    if num > 50:
      if num > 75:
        print("The Nested IF-ELSE Statements")
        print(f"{num} is greater than 75.\n")
      else:
         print("The Nested IF-ELSE Statements")
         print (f"{num} is not greater than 75.\n")
    else:
       print("The Nested IF-ELSE Statements")
       print (f"{num} is not greater than 50.\n")
  else:
     print("The Nested IF-ELSE Statements") 
     print (f"{num} is not greater than 25.\n")
else:
   print("The Nested IF-ELSE Statements")
   print (f"{num} is not greater than 0.\n")


   
  

   
  
