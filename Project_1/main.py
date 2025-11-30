#Expense Tracker Project

expenses =[]  #list of expenses in form of dictionary
print("Welcome To Expenses Tracker")

while True:
    print("======MENU======")
    print("1.Add Exense")
    print("2.View All Expenses")
    print("3.View Total")
    print("4.Exit")

    choice = int(input("Please Enter your choice"))

#Add Expense
    if(choice ==1):
        date = input("Enter date of expense")
        category = input("Enter type of expense")
        description = input("Enter description")
        amount = float(input("Enter amount of expense"))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(expense)
        print("\n Expenses added successfully")

#2. View all Expense
    elif(choice ==2):
        if(len(expenses)==0):
            print("No expenses")
        else:
            print("=====Kharcha======")
            count =1
            for eachk in expenses:
                print(f"Karcha no. {count}-> {eachk["date"]}, {eachk["category"]}, {eachk["description"]}, {eachk["amount"]}  ")
                count = count+1

#3. View total spending
    elif(choice==3):
        total =0
        for eachk in expenses:
            total = total +eachk["amount"]

        print("\n Total amount = ",total)

#4. Exit
    elif(choice==4):
        print("Thank you for using our system")
        break

    else:
        print("Invalid choice")
