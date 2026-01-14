balance = 1000
def check_balance():
    print(f"Your current balance is: ${balance}")
def withdraw(amount):
    global balance
    if amount <= balance:
        balance -= amount
        print(f"Withdraw: ${amount}")
    else:
        print("Insufficient balance!")

withdraw(800)
check_balance()
withdraw(1000)