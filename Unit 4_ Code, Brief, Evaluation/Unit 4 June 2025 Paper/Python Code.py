import random

# Infinite loop ensures user stays here until name validation is complete
while True:
    name = input("What's your name? ").strip()

    # Check length
    if len(name) < 3:
        print("Invalid: Name is too short")
        continue

    # Split using a hyphen for double-barreled names
    parts = name.split("-")

    # Check if all parts contain only letters (no numbers)
    if all(part.isalpha() for part in parts):
        break
    else:
        print("Invalid: No numbers allowed")

print("Hi", name, "!")

while True:
    try:
        age_input = input("What's your age? ")
        age = int(age_input)

        # Validates age is between 6 and 10 inclusive
        if age < 6 or age > 10:
            print("Invalid: Age must be between 6 and 10")
            continue
        else:
            break
    except ValueError:
        # Handles non-whole number inputs
        print("Invalid format: Please enter a number")

# Setup for game mode selection
test_type = input("Only say Add or Subtract: ").capitalize()
valid_test_types = ['Add', 'Subtract']

# Validation loop for game mode
while test_type not in valid_test_types:
    print("Invalid")
    test_type = input("Only say Add or Subtract: ")
    test_type = test_type.capitalize()

# Initialize game variables
question_count = 1
score = 0
MAX_QUESTIONS = 5

# Main game loop runs until 5 questions are asked
while question_count <= MAX_QUESTIONS:
    # Generate two random numbers
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)

    # LOGIC FOR ADDITION
    if test_type == 'Add':
        correct_answer = num1 + num2

        while True:
            try:
                # Ask the question
                user_input = input(f"What is {num1} + {num2}? ")
                user_answer = int(user_input)

                if user_answer == correct_answer:
                    score += 1
                    # Increment question count and break loop to get next numbers
                    question_count += 1
                    print("You have the correct answer!")
                    break
                else:
                    # User was wrong; show answer, count the question as done, and move on
                    question_count += 1
                    print("Wrong answer, the answer is", correct_answer)
                    break

            except ValueError:
                print("You can only choose a number")

    # LOGIC FOR SUBTRACTION
    else:
        correct_answer = num1 - num2

        # Ensure answer is not negative
        while correct_answer < 0:
            num1 = random.randint(1, 10)
            num2 = random.randint(1, 10)
            correct_answer = num1 - num2

        while True:
            try:
                # Ask the question
                user_input = input(f"What is {num1} - {num2}? ")
                user_answer = int(user_input)

                if user_answer == correct_answer:
                    score += 1
                    question_count += 1
                    print("You have the correct answer!")
                    break
                else:
                    question_count += 1
                    print("Wrong answer, the answer is", correct_answer)
                    break

            except ValueError:
                print("You can only choose a number")

# Final output stats
print(f"Hi {name}, who is {age} years old!")
print(f"You got {score} questions right!")
