#atm transaction
ac_balance=int(input("Enter your account balance: "))
withdrawl=int(input("Enter your withdrawal amount: "))
if withdrawl>ac_balance:
   print("Insufficient balance")
elif withdrawl%100!=0:
   print("Enter the amount in multiple of 100")
ac_balance-=withdrawl
print("Transcation successful")
print("Remaining Balance: ",ac_balance)
