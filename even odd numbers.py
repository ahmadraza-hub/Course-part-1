while True:
    user_input = input("Enter the number (or type 'exit' to quit): ")
    if user_input.lower() == 'exit':
        print("Program terminated.")
        break
    if user_input.isdigit() or (user_input.startswith('-') and user_input[1:].isdigit()):
        a = int(user_input)
        if a % 2 == 0:
            print("The number is even")
        else:
            print("The number is odd")
    else:
        print("Invalid input, please enter a valid integer.")