expenseslist = [] 

print("welcome to the expenses tracker")

while True:
    print("======menu======")
    print("1. add expenses")
    print("2. view all expenses")
    print("3. view total expenses")
    print("4. exit")

    choice = int(input("enter your choice: "))

    if choice == 1:
        date = input("kis date par karcha kiya tha: ")
        category = input("kis type ka karcha kiya: ")
        description = input("karcha ka description: ")
        amount = float(input("aap apna amount dalo: "))

        expenses = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenseslist.append(expenses)
        print("\n done bro. expenses add ho gaya")

    elif choice == 2:
        if len(expenseslist) == 0:
            print("\n pehle karcha add karo")
        else:
            print("========ye aapka sara expense========")
            count = 1
            for eachkrcha in expenseslist:
                print(f"karcha number {count} -> {eachkrcha['date']} : {eachkrcha['category']} : {eachkrcha['description']} : {eachkrcha['amount']}")
                count += 1

    elif choice == 3:
        total = 0
        for eachkrcha in expenseslist:
            total += eachkrcha["amount"]

        print("\n total karcha :", total)

    elif choice == 4:
        print("program band ho raha hai")
        break
    else:
        print("invalid choice")



