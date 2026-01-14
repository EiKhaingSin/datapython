def temperature_converter():
    print("--- Temperature Converter ---")
    print("1. Fahrenheit to Centigrade")
    print("2. Centigrade to Fahrenheit")
    
    choice = input("Choose an option (1 or 2): ")
    
    try:
        if choice == "1":
            f = float(input("Enter temperature in Fahrenheit: "))
            # Formula: C = (F - 32) / 1.8
            c = (f - 32) / 1.8
            print(f"{f} Fahrenheit is equal to {c:.2f} Centigrade.")
            
        elif choice == "2":
            c = float(input("Enter temperature in Centigrade: "))
            # Formula: F = (C * 1.8) + 32
            f = (c * 1.8) + 32
            print(f"{c} Centigrade is equal to {f:.2f} Fahrenheit.")
            
        else:
            print("Invalid choice! Please select 1 or 2.")
            
    except ValueError:
        print("Invalid input! Please enter a numeric value for temperature.")


temperature_converter()