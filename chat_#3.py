# mini account system
# account_balance = 100

# def menu():
#     print("""
# Menu:
#         1.See Balace
#         2.Make Deposit
#         3.Withdrawal
#         4.exit
# """)
#     while True:
#         choice = input("Please type in a number option from 1 to 4: ")
#         try:
#             nn = int(choice)
#             return nn
#         except ValueError:
#             print("Invalid, Try again.")

# def deposit(n):
#     balance = account_balance
#     n = int(input("Type in dollar amount you want to deposit: "))
#     if n > balance:
#         ending = balance + n
#         print({
#             "Starting_balace": balance,
#             "Transaction_amount": n,
#             "Ending_balace": ending,
#             "Status" : "Approved"
#             })
#     elif n > 0:
#         ending = balance + n
#         print({
#             "Starting_balace": balance,
#             "Transaction_amount": n,
#             "Ending_balace": ending,
#             "Status" : "Approved"
#             })
#     elif n < 0:
#         print({
#             "Starting_balace": balance,
#             "Transaction_amount": n,
#             "Ending_balace": n,
#             "Status" : "Denied"
#             })
#     else:
#         print("Something went wrong. Try again.")

# def withdrawal(n):
#     balance = account_balance
#     n = int(input("Type in dollar amount you want to withdraw: "))
#     if n < balance > 0:
#          ending = balance - n
#          print({
#             "Starting_balace": balance,
#             "Transaction_amount": n,
#             "Ending_balace": ending,
#             "Status" : "Approved"
#             })
#     elif n > balance:
#         print({
#             "Starting_balace": balance,
#             "Transaction_amount": n,
#             "Ending_balace": balance,
#             "Status" : "Denied"
#             })
#     else:
#         print("Something went wrong. Please try again.")

# def main():
#     n = menu()

#     if n == 1:
#         print(account_balance)
#     if n == 2:
#         deposit(n)
#     if n == 3:
#         withdrawal(n)
#         return n
#     if n == 4:
#         exit()
# main()

def menu(prompt):
    print("""
        Menu:
        1. Deposit
        2, Withdraw 
""")
    choice = input(prompt)
    try:
        n = int(choice)
        return n 
    except ValueError:
        print("Invalid, Try again.")