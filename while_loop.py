save_pin = "1234"
attempts = 3

while attempts > 0:
    input_pin = input ("Enter your PIN (Attempts left: {attempts}):")
    
    if input_pin == save_pin:
        print("Login Success! You can now withdraw money.")
        break
    
    else:
        attempts -= 1
        
        print("Incorrect PIN! Let Try again.")
if attempts == 0:
    print("Your card is blocked. Please contact your bank. ")
