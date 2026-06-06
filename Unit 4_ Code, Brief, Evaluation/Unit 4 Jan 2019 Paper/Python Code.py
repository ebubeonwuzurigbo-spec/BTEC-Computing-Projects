while True:
 try:
# Try to convert it to a float
      user_input=input('Enter the amount of pounds you wanna convert')
      Pounds = float(user_input)

    # Check your specific rule (Invalid if over 2500)
      if Pounds > 2500:
        print('Invalid: Amount must be 2500 or less.')
      else:
        # If we get here, it is a valid number AND under 2500
        break 

 except ValueError:
    # This code runs if they type letters or symbols
    print("Error: Please enter a number (e.g., 500), not text.")
#Does calculations based on the amount of Pounds inputted 
if Pounds <=300:
    #TOTalcost is made and is the money that will betaken away for converting the money
    Totalcost=round((3.5/100)* Pounds, 2)
if Pounds >300 and Pounds <=750:
     Totalcost=round((3/100)*Pounds, 2)
if Pounds > 750 and Pounds<= 1000:
     Totalcost=round((2.5/100)*Pounds,2)
if Pounds > 1000 and Pounds <= 2000:
    Totalcost=round((2/100)*Pounds,2)
else:
    Totalcost=round((1.5/100)*Pounds,2)
# Transactionfee is made as a varibale and set to the current Totalcost so I can output the user what the Transaction fee is (without vat etc)
Transactionfee=Totalcost
#MemofStaff made so the program can check whether to give disocunt or not
MemofStaff=input('Are you a member of staff? Only say Yes if you are')
#Capitalized so the input can be compared to the selection (as its a capital letter)
MemofStaff=MemofStaff.capitalize()
print(MemofStaff)
#User has to put an input or program wont continue 
while not MemofStaff:
    print('Invalid')
    MemofStaff=input('Are you a member of staff? Only say Yes if you are')
#if user is MemofStaff then the discount on total cost is made
if MemofStaff=='Yes':
    Totalcost = round(Totalcost - (5/100) * Totalcost, 2)
    print('Since you are a staff member.You are eligible for a 5% discount!')
    DiscountAmount=5
#if the user aint a memofataff no diacount is made
else:
      DiscountAmount=0
#inputa the currency you want convert your gbp to
CONVERTCURRENCY=input('Input the convert currecy. It can either be USD, EUR, BRL, JPY or TRY')
#makes a list of acceptable inputs one can type
CONVERTCURRENCYLIST= ['USD', 'EUR', 'BRL', 'JPY', 'TRY']
#does not allow user to continue until the user inputs any of the value in the list
while CONVERTCURRENCY not in CONVERTCURRENCYLIST or not CONVERTCURRENCY:
     print( 'Invalid')
     CONVERTCURRENCY=input('Input the convert currecy. It can either be USD, EUR, BRL, JPY or TRY')
#based on what currency the user has converted to, it will convert the gnp to that currency rounding it to 2 decimal places
if CONVERTCURRENCY==CONVERTCURRENCYLIST[0]:
    ConvertedCurrency=round((Pounds-Totalcost)*1.4,2)
if CONVERTCURRENCY==CONVERTCURRENCYLIST[1]:
    ConvertedCurrency=round((Pounds-Totalcost)*1.14,2)
if CONVERTCURRENCY==CONVERTCURRENCYLIST[2]:
    ConvertedCurrency=round((Pounds-Totalcost)*4.77,2)
if CONVERTCURRENCY==CONVERTCURRENCYLIST[3]:
    ConvertedCurrency=round((Pounds-Totalcost)*151.05,2)
else:
    ConvertedCurrency=round((Pounds-Totalcost)*5.68,2)
#outputs how much chosen currency the customer receives, the transaction fee, the discount amount, the total cost.
print('The amount of money you will recieve based on the currency you have chosen is', ConvertedCurrency, CONVERTCURRENCY)
print('Based on the transaction fee of £', Transactionfee, 'and the disocunt amount of', DiscountAmount, '%')





