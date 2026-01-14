def calculate_average():
    print("--- Average Calculator ---")
    
    try:
        
        count = int(input("How many numbers do you want to average? "))
        
        if count <= 0:
            print("Please enter a number greater than 0.")
            return
        total_sum = 0
                    
        for i in range(count):
            num = float(input(f"Enter number {i+1}: "))
            total_sum += num 
                
        average = total_sum / count
        
        print("-" * 20)
        print(f"Total Sum: {total_sum}")
        print(f"The Average is: {average:.2f}")
        
    except ValueError:
        print("Invalid input! Please enter numbers only.")

calculate_average()
