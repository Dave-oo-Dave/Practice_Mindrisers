# ATM Program using Dictionary

users = {}  
# Structure:
# users = {
#     "username": {
#         "password": "pass123",
#         "balance": 1000
#     }
# }

def register():
    username = input("Enter username: ")

    if username in users:
        print("Username already exists.")
        return

    password = input("Enter password: ")
    balance = float(input("Enter initial balance: "))

    users[username] = {
        "password": password,
        "balance": balance
    }

    print("Registration successful.")


def login():
    username = input("Enter username: ")

    if username not in users:
        print("Username not found.")
        return

    password = input("Enter password: ")

    if users[username]["password"] == password:
        print("Login successful.")
        atm_menu(username)
    else:
        print("Incorrect password.")


def atm_menu(username):
    while True:
        print("\n--- ATM MENU ---")
        print("1. Check Balance")
        print("2. Withdraw Money")
        print("3. Logout")

        choice = input("Choose an option: ")

        if choice == "1":
            print("Current Balance:", users[username]["balance"])

        elif choice == "2":
            amount = float(input("Enter amount to withdraw: "))

            if amount <= 0:
                print("Invalid amount.")
            elif amount > users[username]["balance"]:
                print("Insufficient balance.")
            else:
                users[username]["balance"] -= amount
                print("Withdrawal successful.")
                print("Remaining Balance:", users[username]["balance"])

        elif choice == "3":
            print("Logged out.")
            break

        else:
            print("Invalid choice.")


while True:
    print("\n--- MAIN MENU ---")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        print("Exiting program.")
        break
    else:
        print("Invalid choice.")
