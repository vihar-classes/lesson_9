policy_status = input("active policy? ")
claim_timeframe = input("claim filed within time?")
accident_genuine = input("was accident genuine? no fruad? ")
documents_complete = input("documents complete? ")
claim_amount = int(input("what is claim ammount? "))
insured_amount = int(input("what is insured amount? "))
past_fraud = input("was there ever fraud you did?")

if policy_status != 'y':
    print("No recieved (Reason: Policy is not active)")
elif claim_timeframe != 'y':
    print("No recieved (Reason: Claim not filed in time)")
elif accident_genuine != 'y':
    print("No recieved (Reason: Accident not genuine)")
elif documents_complete != 'y':
    print("No recieved (Reason: Documents incomplete)")
elif past_fraud == 'y':
    print("No recieved (Reason: Past fraud detected)")
elif claim_amount > insured_amount:
    print(f"recieved (Reason: Claim amount ${claim_amount} exceeds insured amount ${insured_amount})")
    excess = claim_amount - insured_amount
    print("you need to pay out of pocket: " + str(excess))
else:
    print("Insurance is reeieve")
