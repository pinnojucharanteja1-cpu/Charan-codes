#temparature 
temparature=float(input("Enter temparature: "))
if temparature<20:
    print("Cold")
elif 20<=temparature<=35:
    print("Warm")
elif temparature>35:
    print("Very Hot")