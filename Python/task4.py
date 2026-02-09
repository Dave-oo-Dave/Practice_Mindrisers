"""Program to create a list of usernames and check if they're present in the list or not"""
usernames = ["Thugesh", "Dogesh", "Suresh", "Mukesh"]
names_lower = [name.lower() for name in usernames]
given_name = input("Enter a username to check: ")
if given_name in names_lower or given_name in usernames:
    print(f"Username '{given_name}' is present in the list.")
else:
    print(f"Username '{given_name}' is not present in the list.")