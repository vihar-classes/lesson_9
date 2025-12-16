policy = input("active policy? ")
claimintime = input("claim filed within time?")
genuine = input("was accident genuine? no fruad? ")
documents = input("documents complete? ")
claimam = int(input("what is claim ammount? "))
claimins = int(input("what is insured amount? "))
fraud = input("was there ever fraud you did?")

if policy == 'y' and claimintime == 'y' and genuine == 'y' and documents == 'y' and fraud == 'n' and claimam <= claimins:
    print("Insurance is reeieve")
else:
    print("No recieved")
