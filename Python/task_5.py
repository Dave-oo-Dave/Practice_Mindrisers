"""Program to create a dictionary of usernames and passwords, extract all the usernames from dictionary, input username from user and check if it is present in the dictionary or not """       

username_password__store = {
    "Thugesh": "Thugesh@123",
    "Dogesh": "Dogesh@123",
    "Suresh": "Suresh@123",
    "Mukesh": "Mukesh@123"
}

usernames = list(username_password__store.keys())
if input("Enter a username to check: ") in usernames:
    print("Username is present in the dictionary.")
else:
    print("Username is not present in the dictionary.") 
