#Simple register and login system using dictionary and json
#Dictionary is a collection of key-value pairs. It is ordered, changeable, and indexed.

# capitals: dict[str, str] = {
#     "India": "New Delhi",
#     "USA": "Washington, D.C.",
#     "France": "Paris",
#     "Germany": "Berlin"
# }

# # Accessing values using keys
# print("Capital of India is:", capitals["India"])

# # Adding a new key-value pair
# capitals["Italy"] = "Rome"
# print("Updated capitals dictionary:", capitals)

# # Modifying an existing value
# capitals["Germany"] = "Munich"
# print("Modified capitals dictionary:", capitals)

def operation(method):
    username = input("Enter Username: ")
    password = input("Enter Password: ")
    if method == "Register" :
        dict_credential={username:password}
        print("Registration successful.")
        
        
    elif method == "Login":
        if username in dict_credential and dict_credential[username] == password:
            print("Login Successful")
        else:
            print("Login failed. Incorrect username or password.")


while True:
    print("\n --- MENU ---")
    print("1. Register")
    print("2. Login")
    print("3. Exit")
    choice = input("\n Choose an option: ")
    if choice == "1":
        operation("register")
    elif choice == "2":
        operation("login")
    elif choice == "3":
        break
    else:
        print("Invalid choice.")