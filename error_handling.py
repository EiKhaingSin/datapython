def safe_withdraw():
    try:
        amount = int(input("Enter amount to withdraw: "))
        print(f"Processing ${amount} ...")
    except ValueError:
        print("Invalid input! Please enter number only (e.g., 500).")
        
safe_withdraw()