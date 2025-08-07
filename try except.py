while True:
    user_input = input("Enter the number (or type 'exit' to quit): ")
    if user_input.lower() == 'exit':
        print("Program terminated.")
        break
    try:
        a = int(user_input)
        if a % 2 == 0:
            print("The number is even")
        else:
            print("The number is odd")
    except ValueError:
        print("Invalid input, please enter a valid integer.")         git add "d:/Course part 1/try except.py"
        git commit -m "Add try except example file"
        git push origin main        git add "d:/Course part 1/try except.py"
        git commit -m "Add try except example file"
        git push origin main