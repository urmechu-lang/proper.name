#This is activity1
Medical_cause=(input("Enter an medical cause:,Y/N"))
if Medical_cause=="Y":
    print("You are allowed")
else:
    attendance=int(input("Your attendance here:"))
    if attendance>=75:
        print("Your are now eligible,and allowed")
    else:
        print(" your failed/don't come near 45% radius of this building")
#This is activity2
#34567890
#567890
Units=int(input("Enter the amounts of electricity you have consumed: "))
if Units<=50:
    amount= Units*2.40
    Tax= 5
elif Units<=60:
    amount= Units*2.80
    Tax=5
elif Units<=200:
    amount=Units*3.20
    Tax=5
else:
    amount=Units*4.60
    Tax=5
Total=Tax+amount 
print(Total)




