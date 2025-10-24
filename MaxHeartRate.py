from module import calcHR

heartRates = []

while True:

    try:
        age = int(input("Enter the age of the person: "))
        
        maxHeartRate = calcHR(age)
        print(f"Your max heart rate is {maxHeartRate:.2f}")
        heartRates.append(maxHeartRate)
        if maxHeartRate > 180:
            print("Exercise More")
        elif maxHeartRate < 160:
            print("Take care")
        else:
            print("Keep up the good work")
    except ValueError:
        print("Invalid Input")
    
    while True:
        choice = input("Another Calculation? y/n: ")
        if choice == "y":
            break
        elif choice == "n":
            print(f"Heart rates had max value of {max(heartRates):.2f}")
            exit()
        else:
            print("Invalid Input")
            
