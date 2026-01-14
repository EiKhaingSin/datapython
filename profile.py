users = {
    "mgmg": {"pin": "1111", "balance": 1000},
    "susu": {"pin": "2222", "balance": 5000},
    "koko": {"pin": "3333", "balance": 2500}
}

def atm_system():
    print("=== Welcome to Python Digital Bank ===")
    
    
    username = input("Enter username: ").lower()
    
    if username in users:
        
        attempts = 3
        while attempts > 0:
            pin = input(f"Enter PIN for {username} ({attempts} attempts left): ")
            
            if pin == users[username]["pin"]:
                print(f"\nLogin Successful! Hello {username.capitalize()}.")
                
                
                while True:
                    print("\n1. Check Balance\n2. Withdraw Money\n3. Exit")
                    choice = input("Select an option (1-3): ")
                    
                    if choice == "1":
                        print(f"Current Balance: ${users[username]['balance']}")
                    
                    elif choice == "2":
                        try:
                            amount = int(input("Enter amount to withdraw: "))
                            if amount <= users[username]["balance"]:
                                users[username]["balance"] -= amount
                                print(f"Successfully withdrawn ${amount}.")
                                print(f"New Balance: ${users[username]['balance']}")
                            else:
                                print("Insufficient balance!")
                        except ValueError:
                            print("Invalid Input! Please enter numbers only.")
                            
                    elif choice == "3":
                        print("Thank you for using our bank. Goodbye!")
                        return 
                    else:
                        print("Invalid option. Try again.")
                break 
            else:
                attempts -= 1
                print("Incorrect PIN!")
        
        if attempts == 0:
            print("\nAccess Denied: Your card is blocked.")
    else:
        print("User not found!")


atm_system()