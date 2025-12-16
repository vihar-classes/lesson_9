category_selection = input("Select a major category (Bike/Car): ").lower()

if category_selection == 'bike':
    bike_model = input("Choose a bike model (Sport/Cruiser): ").lower()
    
    if bike_model == 'sport':
        print("Selected Ride: Sport Bike.")
    elif bike_model == 'cruiser':
        print("Selected Ride: Cruiser Bike.")
    else:
        print("Invalid bike model selection.")

elif category_selection == 'car':
    car_model = input("Choose a car model (Sedan/SUV): ").lower()
    
    if car_model == 'sedan':
        print("Selected Ride: Sedan Car.")
    elif car_model == 'suv':
        print("Selected Ride: SUV Car.")
    else:
        print("Invalid car model selection.")

else:
    print("Invalid major category selection. Please choose 'Bike' or 'Car'.")
