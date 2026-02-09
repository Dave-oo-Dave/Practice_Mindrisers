# predefined username and password store
users = {
    "admin": "admin123",
    "ram": "ram@123",
    "sita": "sita@123"
}

def login(user_data):
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in user_data and user_data[username] == password:
        print("Login Successful")
    else:
        print("Invalid username or password")

# calling the function
login(users)
