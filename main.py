expensesList = []  #list of all expenses in form of dictionary
print("Welcome to Expense Tracker : Kharcha kam kiya karo ") 

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Khrcha")
    print("4. Exit")

    choice = int(input("Please Enter Your Choice : "))

#ADD Expense
    if(choice == 1):
        date = input("kis date par khrcha kiya tha?: ")
        category = input("Kis type ka khrcha kiya? (Food, Travel, Makeup, Books):")
        description = input("Aur detail dedo: ")
        amount = float(input("Enter the amount: "))

        # dictionary
        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        #add expense dictionary to list expenses

        expensesList.append(expense)
        print(" \n DONE bro, Expense is added successfully")

    # 2. View ALL EXPENSES
    elif (choice == 2):
         if( len(expensesList) == 0):
             print("No Expenses Added. Jao pehle khrcha karo.")
         else:
             print("==== Ye y aapka sara expense =====")
             count = 1
             for eachkharcha in expensesList:
                 print(f"Kharcha Number {count} -> {eachkharcha["date"]}, {eachkharcha["category"]}, {eachkharcha["description"]}, {eachkharcha["amount"]}")
                 count = count + 1

    # 3. View Total Spending
    elif (choice == 3):
        total = 0
        for eachkharcha in expensesList:
            total = total + eachkharcha["amount"]
        print("\n TOTAL KHARCHA = ", total)

    # 4. EXIT
    elif(choice == 4):
        print("Dhanyabad aapne hamara system use kiya")
        break
    else:
        print("INVALID CHOICE. TRY AGAIN")
                 
