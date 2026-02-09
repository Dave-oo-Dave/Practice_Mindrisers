"""Program to create a list of usernames and check if they're present in the list or not using functions."""
usernames = ["Thugesh", "Dogesh", "Suresh", "Mukesh"]
def is_username_present(name_list, name_to_check):
    names_lower = [name.lower() for name in name_list]
    return name_to_check in names_lower or name_to_check in name_list
given_name = input("Enter a username to check: ")
if is_username_present(usernames, given_name):
    print(f"Username '{given_name}' is present in the list.")
else:
    print(f"Username '{given_name}' is not present in the list.")