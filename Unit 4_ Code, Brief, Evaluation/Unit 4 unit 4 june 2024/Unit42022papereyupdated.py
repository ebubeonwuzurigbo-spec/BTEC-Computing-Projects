CompanyName=input('Whats the company name?')
while len(CompanyName)<3:
    print('Invalid')
    CompanyName=input('Whats the company name?')
CompanyName=CompanyName.capitalize()  
CompanyNumber = input('Whats the customer number?')
while not CompanyNumber or not CompanyNumber.isdigit() or len(CompanyNumber)!=11:
    print('Invalid')
    CompanyNumber=input('Whats the company number?')
Quantity=int(input('Whats the quantity?'))
while Quantity<5 or Quantity>100:
    print('Invalid')
    Quantity=int(input('Whats the quantity?'))
Smartphonetypelist=['Basic','Standard','Superior']
SmartphoneType=input('What phone type do oyu want? You can only choose Basic, which is at £250, Standard which is at £450 and Superior which is at £950')

SmartphoneType=SmartphoneType.capitalize()
while SmartphoneType not in Smartphonetypelist:
    print('Invalid')
    SmartphoneType = input('What phone type do oyu want? You can only choose Basic, which is at £250, Standard which is at £450 and Superior which is at £950')
    SmartphoneType = SmartphoneType.capitalize()
if SmartphoneType == Smartphonetypelist[0]:
    cost=250*Quantity
elif SmartphoneType == Smartphonetypelist[1]:
    cost=450*Quantity
else:
    cost=950*Quantity
Setupoptionlist=['A', 'B']
Setupoption=input('Whats the required setup option required for the smartphones? You can only choose A whihc costs you £30 per smartphone or B which costs you £50 per smartphone')
Setupoption=Setupoption.capitalize()
while Setupoption not in Setupoptionlist:
    print('Invalid')
    Setupoption=input('Whats the required setup option required for the smartphones? You can only choose A whihc costs you £30 per smartphone or B which costs you £50 per smartphone')
if Setupoption==Setupoptionlist[0]:
    TotalCost=cost+(30*Quantity)
elif Setupoption==Setupoptionlist[1]:
    TotalCost=cost+(50*Quantity)
Totalcostwvat=TotalCost+(TotalCost*(20/100))
print('Hi', CompanyName, 'whose number is', CompanyNumber,'. The quantity of smartphones youve requested is', Quantity)
print('You requested for the', SmartphoneType, 'type which each costs £', cost/Quantity, 'and altogether costs £', cost)
print('You have picked', Setupoption, 'as your setup option. Your setup option costs £', ((TotalCost-cost)/Quantity), 'per smartphone and £', (TotalCost-cost),'altogether.')
print('In total you have to pay £', TotalCost,'with 20% in vat, making the final cost £', Totalcostwvat)




