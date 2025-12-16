def Bill(Units):
    if Units < 50:
        Cost = 2.60
        Taxes = 25
    elif Units < 100:
        Cost = 3.25
        Taxes = 35
    elif Units < 200:
        Cost = 5.26
        Taxes = 45
    else:
        Cost = 8.45
        Taxes = 75

    Total = Units * Cost + Taxes
    
    return Total, Cost, Taxes

try:
    Units = float(input("Enter: "))

    if Units < 0:
        print("Invalid.")
    else:
        Total, Rate, Fixed = Bill(Units)

        print(f"Units: {Units:.2f}")
        print(f"Rate: {Rate:.2f}")
        print(f"Charges: {Units * Rate:.2f}")
        print(f"Tax: {Fixed:.2f}")
        print(f"Bill: {Total:.2f}")

except ValueError:
    print("Invalid.")
