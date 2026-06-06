# --- User Information and Address Input ---

# Ask for the customer's name. The corrected typo "yoru" to "your".
customername = input("What's your name? ")
# Loop until the user enters something. This prevents an empty name.
while not customername:
    print('Invalid input: Name cannot be empty.')
    customername = input("What's your name? ")

# Start an infinite loop to ask for the house number. The loop will only end when a valid number is entered.
while True:
    HouseNumber_input = input('What\'s the house num? ')
    # Nested loop to ensure the input isn't empty before proceeding.
    while not HouseNumber_input:
        print('Invalid: Input cannot be empty.')
        HouseNumber_input = input('What\'s the house num? ')

    # Use a try-except block to handle cases where the input is not a number (e.g., "abc").
    try:
        # Convert the user's input string into an integer.
        HouseNumber = int(HouseNumber_input)
        # Check if the number is positive or zero.
        if HouseNumber >= 0:
            break  # If valid, exit the loop.
        # If the number is negative, print an error message.
        else:
            print('Invalid: House number cannot be negative.')
    # If int() fails (e.g., input is "abc"), this block will run.
    except ValueError:
        print('Invalid: Please enter a whole number.')

# Ask for the second line of the address and ensure it's not empty.
SecondlineofAddress = input('Input second line of address: ')
while not SecondlineofAddress:
    print('Invalid input: Address cannot be empty.')
    SecondlineofAddress = input('Input second line of address: ')

# Ask for the city and ensure it's not empty.
City = input('Input city: ')
while not City:
    print('Invalid input: City cannot be empty.')
    City = input('Input city: ')


# --- Lawn Care Product Selection ---

# Define a list of valid options for lawn care quality.
valid_choices = ['No', 'Luxury', 'Standard', 'Economy']
# Prompt the user to select a quality level.
Quality = input('Do you want to select the Quality of the lawn care product? (No/Luxury/Standard/Economy): ')

# Start a loop to validate the user's choice.
while True:
    # Ensure the input is not empty.
    if not Quality:
        print('Invalid input: Cannot be empty.')
    # Capitalize the first letter to match the 'valid_choices' list format (e.g., 'luxury' becomes 'Luxury').
    elif Quality.capitalize() in valid_choices:
        Quality = Quality.capitalize()
        break # If the choice is valid, exit the validation loop.
    # If the choice is not in the list, inform the user and repeat the prompt.
    else:
        print('Invalid input. Please try again.')

    Quality = input('Enter either No, Luxury, Standard, or Economy: ')


# --- Lawn Dimensions Input ---

# Loop to get and validate the lawn width.
while True:
    width_input = input('Input width of lawn (between 2 and 30): ')
    # Use try-except to prevent crashes if text is entered.
    try:
        widthoflawn = int(width_input)
        # Check if the width is within the valid range.
        if 2 <= widthoflawn <= 30:
            break # Exit the loop if valid.
        else:
            print('Invalid: Width must be between 2 and 30.')
    except ValueError:
        print('Invalid: Please enter a whole number for the width.')

# Loop to get and validate the lawn length.
while True:
    length_input = input('Input length of lawn (between 2 and 30): ')
    # Use try-except to prevent crashes if text is entered.
    try:
        lengthoflawn = int(length_input)
        # Check if the length is within the valid range.
        if 2 <= lengthoflawn <= 30:
            break # Exit the loop if valid.
        else:
            print('Invalid: Length must be between 2 and 30.')
    except ValueError:
        print('Invalid: Please enter a whole number for the length.')


# --- Cost Calculation ---

# Calculate the total area of the lawn.
totalarea = lengthoflawn * widthoflawn
totalarea = round(totalarea, 2) # Round to 2 decimal places.

# Calculate the cost of labour based on the area.
Costoflabour = round(0.5 * totalarea, 2)

# Calculate the cost of the lawn care product based on the chosen quality.
if Quality != 'No':
    if Quality == 'Luxury':
        CostofLawncare = round(totalarea * 1.5, 2)
    elif Quality == 'Standard':
        CostofLawncare = round(totalarea * 0.8, 2)
    elif Quality == 'Economy':
        CostofLawncare = round(totalarea * 0.45, 2)
else:
    # If the user chose 'No', the cost is zero.
    CostofLawncare = 0

# Calculate the total cost before tax.
totalcost = round(CostofLawncare + Costoflabour, 2)
# Calculate the final total cost including a 20% VAT (Value Added Tax).
totalcostwvat = round(totalcost + ((20 / 100) * totalcost), 2)


# --- Final Output ---

# Print a summary of the customer's information and calculated costs.
print('--- Your Quotation ---')
print('Hi there', customername, '! Your Address is', HouseNumber, SecondlineofAddress, City)
print('The total area of the lawn is:', totalarea, 'square meters')
print('The cost of labour for cutting the lawn is £', Costoflabour)

# Only show the lawn care cost if a product was selected.
if CostofLawncare != 0:
    print('The cost for', Quality, 'lawn care is £', CostofLawncare)

# Display the final costs to the user.
print('The total cost is £', totalcost, 'and £', totalcostwvat, 'with VAT.')