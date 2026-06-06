customername=input('Whats yoru name')
HouseNumber=input('Whats your house number?')
while not HouseNumber.isdigit():
     print('Invalid')
     HouseNumber=input('Whats your house number?')
SecondlineofAddress=input('Input second line of address')
City=input('input city')
valid_choices = ['No', 'Luxury', 'Standard', 'Economy']
Quality = input('Do you want to select the Quality of the lawn care product? (No/Luxury/Standard/Economy): ')
Quality = Quality.capitalize()
while Quality not in valid_choices:
    print('Invalid input. Please try again.')
    Quality = input('Enter either No, Luxury, Standard, or Economy: ')
    Quality = Quality.capitalize()
widthoflawn=int(input('input width of lawn'))
while widthoflawn <2 or widthoflawn >30:
    print('Invalid')
    widthoflawn=int(input('input width of lawn'))
lengthoflawn=int(input('input length of lawn'))
while lengthoflawn <2 or lengthoflawn >30:
    print('Invalid')
    lengthoflawn=int(input('input width of lawn'))
totalarea=lengthoflawn *widthoflawn
totalarea=round(totalarea, 2)
Costoflabour= round(0.5 * totalarea, 2)
if Quality !='No':
    if Quality=='Luxury':
        CostofLawncare=round(totalarea*1.5, 2)
    elif Quality=='Standard':
        CostofLawncare=round(totalarea*0.8 , 2)
    elif Quality=='Economy':
        CostofLawncare=round(totalarea*0.45, 2)
    else:
        CostofLawncare=0
totalcost=round(CostofLawncare+Costoflabour,2)
totalcostwvat=round(totalcost+((20/100)*totalcost),2)

# Corrected print statement with commas added
print('Hi there', customername, 'Your Address is', HouseNumber, SecondlineofAddress, City, 'The total area of the lawn is', totalarea, 'The cost of labour for cutting the lawn is', Costoflabour)

if CostofLawncare!=0:
    print('The cost of lawncare is', CostofLawncare)

# Corrected print statement with a comma added
print('The totalcost with and without vat is', totalcost, 'and', totalcostwvat)