#Program to register and login a user using list
users=[]
def operation(method):
    username=input("Enter Username: ")
    if method=="register":
        if username in users:
            print("Username already exists. Please choose a different username.")
            return
        else:
            users.append(username)
        print(users)
    elif method=="login":
        if username in users:
            print("Login Successful")
    else:
        print("Login failed. Username not found")
    


while True:    
    choice1 = input("Choose 1 for register, 2 for login, and 3 for exit : ")
    if choice1=="1":
        operation("register")
    elif choice1=="2":
        operation("login")
    elif choice1=="3":
        break
    else:
        print("Invalid choice")
       