# WAP to check the eligibility criteria for voting
age=15
if age>=18:
    print("Eligible for Voting")
else:
    print("Not Eligle for Voting")
# WAP to check the eligibility criteria for participating in election
if age>=18 and age<21:
    print("Only eligible for voting")
else:
    print("Not eliglble for both") 
# WAP to check the eligibility criteria for voting & participating in election
age=int(input("Enter the age:"))
if age>=21:
    print("Eligible for Voting and Participating in election")
elif age>=18 and age<21:
    print("Only eligible for voting")
else:
    print("Not eliglble for both") 