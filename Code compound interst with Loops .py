#Yubelis Martinez
#Code Compound Interest w/LOops
#I enjoyed this assignment, my favorite part was fixing the syntax effors.
#Also being able to copy paste is a life saver. 

##-------INPUT VALIDATION-----------
#ORIGINAL Deposit
while True:
    sInput1 = input("What is the original deposit?")
    try:
        fDeposit = float(sInput1)
        if fDeposit > 0:
            break
        else:
            print("must be a positive number")

    except ValueError:
        print("must be a vaild number")

#INterest Rate
while True:
    sInput2 = input("What is the interst rate?")
    try:
        fRate = float(sInput2)
        if fRate > 0:
            break
        else:
            print("must be a positive number")

    except ValueError:
        print("must be a vaild number")
        
fRatetemp = fRate / 100

fMonthlyRate = fRatetemp /12

#Number of Months
while True:
    sInput3 = input("How many months?")
    try:
        iMonths = int(sInput1)
        if iMonths > 0:
            break
        else:
            print("must be a positive number")

    except ValueError:
        print("must be a vaild number")
#Goal AMount 
while True:
    sInput4 = input("What is the goal amuont?")
    try:
        fDeposit = float(sInput4)
        if fDeposit > 0:
            break
        else:
            print("must be a positive number")

    except ValueError:
        print("must be a vaild number")

#DISPLAY COMPOUND INTEREST for each month
fBalance = fDeposit


for IMonths in range(1, iMonths + 1):
    fInterest = fBalance * fMonthlyRate
    fBalance = fInterest
    print(f' Month: {iMonths} Account balance: ${fBalance:,.2f}')

iMonths_goal = 0
fBalance = fDepsoit
while fBalance < fGoal:
    fInterest +fBalance * fMonthlyRate
    fBalance = fInterest
    IMonths_Goal += 1

if iMonths_goal > 0:
    print(f' it will take: {iMonths_Goal:,} months to reach ${fGoal:,}')




    







