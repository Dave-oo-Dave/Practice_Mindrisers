"""Program to create a dictionary of usernames and passwords, extract all the usernames from dictionary using while loops, and input username from user and check if it is present in the dictionary or not  using functions."""
user_dict = {
    "Thugesh": "password123",
    "Dogesh": "dogesh123",
    "Suresh": "suresh456",
    "Mukesh": "mukesh789"
}   
def extract_usernames(user_dict):
    usernames = []
    keys = list(user_dict.keys())
    index = 0
    while index < len(keys):
        usernames.append(keys[index])
        index += 1
    return usernames
def is_username_present(user_dict, username):
    return username in user_dict
usernames = extract_usernames(user_dict)
print("Usernames in the dictionary:", usernames)
given_username = input("Enter a username to check: ")
if is_username_present(user_dict, given_username):
    print(f"Username '{given_username}' is present in the dictionary.")
else:
    print(f"Username '{given_username}' is not present in the dictionary.") 