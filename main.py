medical = input("Do you have a medical cause? (y,n)> ").lower()
attendance = float(input("Attendance percentage?> "))

if medical == 'y':
    print("allowed to take exam.")
elif medical == 'n':
    if attendance > 75:
        print("allowed to take exam.")
    else:
        print("not allowed to take exam.")
else:
    print("invalid input sybau")
