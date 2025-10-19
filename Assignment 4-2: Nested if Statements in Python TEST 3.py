employeeName = "Jenna Jenkins"
numberOfShifts = 15
numberOfTransactions = 30
transactionDollarValue = 25000

productivityScore = (transactionDollarValue / numberOfTransactions) / numberOfShifts

if productivityScore <= 30:
    bonus = 50
else:
    if productivityScore < 70:
        bonus = 75
    else:
        if productivityScore < 200:
            bonus = 100
        else:
            bonus = 200

print("Employee Name:", employeeName)
print("Employee Bonus: $", bonus)
