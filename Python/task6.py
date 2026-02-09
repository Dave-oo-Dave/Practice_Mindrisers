# Dictionary of usernames and passwords
username_password_store = {
    "Thugesh": "Thugesh@123",
    "Dogesh": "Dogesh@123",
    "Suresh": "Suresh@123",
    "Mukesh": "Mukesh@123"
}

# Extract usernames using a loop
usernames = []
for key in username_password_store:
    usernames.append(key)

# Take input from user
user_input = input("Enter a username to check: ")

# Check presence using a loop
found = False
for name in usernames:
    if name == user_input:
        found = True
        break

# Display result
if found:
    print("Username is present in the dictionary.")
else:
    print("Username is not present in the dictionary.")
