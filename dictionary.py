users_balance = {
    "mgmg" : 1000,
    "eikhaingsin" : 1500,
    "thantzin" : 2000
}

def withdraw(name, amount):
    if name in users_balance:
        if amount <= users_balance[name]:
            users_balance[name] -= amount
            print(f"{name}, you have withdraw ${amount}.")
        else:
            print(f"{name}, insufficient balance1")
    else:
        print(f"Error: User {name} is not found!")

withdraw("mgmg", 500)
withdraw("eikhaingsin", 200)