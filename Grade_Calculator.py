import time
import os

# Wrap everything in a loop so the app can restart
while True:
    name = """
  ____               _         ____      _            _       _             
 / ___|_ __ __ _  __| | ___   / ___|__ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |  _| '__/ _` |/ _` |/ _ \ | |   / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |_| | | | (_| | (_| |  __/ | |__| (_| | | (__| |_| | | (_| | || (_) | |   
 \____|_|  \__,_|\__,_|\___|  \____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
    """

    os.system('cls' if os.name == 'nt' else 'clear')
    print(name)
    
    # 1. Get the score input from the user
    user_input = input("Please enter your score (e.g., 45/50): ")

    # 2. Show a thinking message and pause for 2 seconds
    print("Thinking...")
    time.sleep(2) 

    # 3. Split the input string at the '/' character
    parts = user_input.split("/")

    # Convert the text parts into numbers
    scored = float(parts[0])
    total = float(parts[1])

    # 4. Calculate the percentage
    percentage = (scored / total) * 100

    # 5. Determine the grade
    if percentage >= 90:
        grade = "A"
        message = "Amazing work!"
    elif percentage >= 80:
        grade = "B"
        message = "Good job!"
    elif percentage >= 70:
        grade = "C"
        message = "Nice try!"
    elif percentage >= 60:
        grade = "D"
        message = "Better luck next time!"
    else:
        grade = "F"
        message = "Oh no..."

    # 6. Display the results
    print("\n--- Results ---")
    print("Percentage:", round(percentage, 2), "%")
    print("Your Grade:", grade)
    print("")
    print(message)


    print("\n-------------------------\n")
    
    # 7. Ask what to do next
    choice = input("Press [Enter] to restart, or type 'q' to quit: ").lower()
    
    # If the user types 'q', break out of the loop and end the program
    if choice == 'q':
        print("Goodbye!")
        break
    else:
        # Clear the terminal screen based on the operating system
        os.system('cls' if os.name == 'nt' else 'clear')