balance = 1000
save_pin = "12345"
def withdraw_with_pin(amount, pin):
    global balance
    if pin == save_pin:
        print("PIN is correct!")
        if amount <= balance:
            balance -= amount
            print(f"withdraw: ${amount}")
        else:
            print("Insufficient balance!")
    else:
        print("Incorrect PIN! Access denied.")

withdraw_with_pin(700, "12345")
withdraw_with_pin(200, "54321")