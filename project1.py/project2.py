# expenseslist = []

# print("welcome to the my office")

# while True:

#     print("======== apko kis type ki job chaywe he ========")
#     print("1. ADD EXPENSES")
#     print("2. VIEW ALL EXPENSES")
#     print("3. VIEW TOTAL EXPENSES")
#     print("4. EXIT")

#     choice = int(input("ENTER YOUR CHOICE: "))

#     if choice == 1:

#         date = input("AJ KI DATE DALO AAP: ")   
#         categaroy = input("AAP NE KIS TYPE KA JOB CHAYE HE: ")
#         description = input("AAP KO JOB KYU CHAYE HE: ")
#         amount = float(input("AAP KO KITNA AMOUNT CHYAE HE: "))

#         expenses = {
#             "date": date,
#             "categaroy": categaroy,
#             "description": description,
#             "amount": amount
#         }

#         expenseslist.append(expenses)

#         print("\nDONE APKA EXPENSE ADD HO GAYA")

#     elif choice == 2:

#         if len(expenseslist) == 0:
#             print("PAHELE EXPENSE ADD KARO")

#         else:
#             print("YE APKA EXPENSE")

#             count = 1

#             for golu in expenseslist:
#                 print(f"karcha number {count} -> {golu['date']}, {golu['categaroy']}, {golu['description']}, {golu['amount']}")
#                 count += 1

#     elif choice == 3:

#         total = 0

#         for golu in expenseslist:
#             total += golu["amount"]

#         print("\nTotal karcha =", total)

#     elif choice == 4:

#         print("THANK YOU USED TO MY SYSTEM")
#         break

#     else:
#         print("invalid choice try again")



marks =int(input("enter your marks: "))


if marks >= 90:
    print("Grade A")

elif marks >= 80:
    print("Grade B")

