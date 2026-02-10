import os
import tkinter as tk
from tkinter import messagebox, simpledialog

USER_FILE = "users.txt"
BOOK_FILE = "books.txt"
BORROW_FILE = "borrowed.txt"


# ----------------------------
# INITIALIZE FILES
# ----------------------------
def initialize_files():
    if not os.path.exists(USER_FILE):
        with open(USER_FILE, "w") as f:
            f.write("username,password\n")

    if not os.path.exists(BOOK_FILE):
        with open(BOOK_FILE, "w") as f:
            f.write("id|type|name|author|pages|price|size\n")

    if not os.path.exists(BORROW_FILE):
        with open(BORROW_FILE, "w") as f:
            f.write("username|book_id\n")


initialize_files()


# ----------------------------
# USER SYSTEM
# ----------------------------
class UserSystem:

    def register(self, username, password):
        username = username.strip()
        password = password.strip()
        try:
            with open(USER_FILE, "r") as f:
                lines = f.readlines()
            # Check if username already exists (case-insensitive)
            for line in lines[1:]:
                parts = line.strip().split(",")
                if len(parts) != 2:
                    continue
                stored_username, _ = parts
                if stored_username.strip().lower() == username.lower():
                    return False
            # Add new user
            with open(USER_FILE, "a") as f:
                f.write(f"{username},{password}\n")
            return True
        except Exception as e:
            print("Register Error:", e)
            return False

    def login(self, username, password):
        username = username.strip()
        password = password.strip()
        try:
            with open(USER_FILE, "r") as f:
                lines = f.readlines()
            for line in lines[1:]:
                parts = line.strip().split(",")
                if len(parts) != 2:
                    continue
                stored_username, stored_password = parts
                if stored_username.strip().lower() == username.lower() and stored_password.strip() == password:
                    return True
            return False
        except Exception as e:
            print("Login Error:", e)
            return False



# ----------------------------
# BOOK CLASSES
# ----------------------------
class Book:
    def __init__(self, book_id, name, author, pages, price):
        self.book_id = book_id
        self.name = name
        self.author = author
        self.pages = pages
        self.price = price

    def display_info(self):
        return (
            f"ID: {self.book_id}\n"
            f"Name: {self.name}\n"
            f"Author: {self.author}\n"
            f"Pages: {self.pages}\n"
            f"Price: {self.price}\n"
            f"Type: Physical Book\n"
        )

    def get_data_line(self):
        return f"{self.book_id}|{self.name}|{self.author}|{self.pages}|{self.price}|None\n"


class Ebook(Book):
    def __init__(self, book_id, name, author, pages, price, size):
        super().__init__(book_id, name, author, pages, price)
        self.size = size

    def display_info(self):
        return (
            f"ID: {self.book_id}\n"
            f"Name: {self.name}\n"
            f"Author: {self.author}\n"
            f"Pages: {self.pages}\n"
            f"Price: {self.price}\n"
            f"Type: Ebook\n"
            f"Size: {self.size}\n"
        )

    def get_data_line(self):
        return f"{self.book_id}|{self.name}|{self.author}|{self.pages}|{self.price}|{self.size}\n"


# ----------------------------
# LMS SYSTEM
# ----------------------------
class LMS:

    def generate_new_id(self):
        try:
            with open(BOOK_FILE, "r") as f:
                lines = f.readlines()
            ids = [int(line.strip().split("|")[0]) for line in lines[1:] if line.strip()]
            return max(ids) + 1 if ids else 1
        except:
            return 1

    def add_book(self, book):
        try:
            with open(BOOK_FILE, "r") as f:
                lines = f.readlines()

            # Check for duplicates: same name and author
            for line in lines[1:]:
                if not line.strip():
                    continue
                parts = line.strip().split("|")
                stored_name, stored_author = parts[1].strip(), parts[2].strip()
                if stored_name.lower() == book.name.lower() and stored_author.lower() == book.author.lower():
                    return False  # Duplicate found

            # Append new book
            with open(BOOK_FILE, "a") as f:
                f.write(book.get_data_line())
            return True
        except Exception as e:
            print("Add Book Error:", e)
            return False
        
    def remove_book(self, book_id):
        try:
            with open(BOOK_FILE, "r") as f:
                lines = f.readlines()
            header = lines[0]
            new_lines = [header]
            removed = False
            for line in lines[1:]:
                stored_id = line.strip().split("|")[0]
                if stored_id == str(book_id):
                    removed = True
                else:
                    new_lines.append(line)
            with open(BOOK_FILE, "w") as f:
                f.writelines(new_lines)
            return removed
        except Exception as e:
            print("Remove Book Error:", e)
            return False

    def search_book_by_name(self, name):
        try:
            with open(BOOK_FILE, "r") as f:
                lines = f.readlines()
            for line in lines[1:]:
                data = line.strip().split("|")
                if data[2].lower() == name.lower():
                    if data[1] == "Ebook":
                        return Ebook(data[0], data[2], data[3], data[4], data[5], data[6])
                    else:
                        return Book(data[0], data[2], data[3], data[4], data[5])
            return None
        except Exception as e:
            print("Search Error:", e)
            return None

    def get_all_books(self):
        books = []
        try:
            with open(BOOK_FILE, "r") as f:
                lines = f.readlines()
            for line in lines[1:]:
                data = line.strip().split("|")
                if data[1] == "Ebook":
                    books.append(Ebook(data[0], data[2], data[3], data[4], data[5], data[6]))
                else:
                    books.append(Book(data[0], data[2], data[3], data[4], data[5]))
        except Exception as e:
            print("Display Error:", e)
        return books

    # ---------------- Borrow/Return ----------------
    def borrow_book(self, username, book_id):
        try:
            all_books = [b.book_id for b in self.get_all_books()]
            if str(book_id) not in all_books:
                return "Book Not Found"
            with open(BORROW_FILE, "r") as f:
                lines = f.readlines()
            for line in lines[1:]:
                user, b_id = line.strip().split("|")
                if b_id == str(book_id):
                    return "Already Borrowed"
            with open(BORROW_FILE, "a") as f:
                f.write(f"{username}|{book_id}\n")
            return "Success"
        except Exception as e:
            print("Borrow Error:", e)
            return "Error"

    def return_book(self, username, book_id):
        try:
            with open(BORROW_FILE, "r") as f:
                lines = f.readlines()
            header = lines[0]
            new_lines = [header]
            returned = False
            for line in lines[1:]:
                user, b_id = line.strip().split("|")
                if user == username and b_id == str(book_id):
                    returned = True
                else:
                    new_lines.append(line)
            with open(BORROW_FILE, "w") as f:
                f.writelines(new_lines)
            return returned
        except Exception as e:
            print("Return Error:", e)
            return False

    def get_user_borrowed_books(self, username):
        borrowed_ids = []
        try:
            with open(BORROW_FILE, "r") as f:
                lines = f.readlines()
            for line in lines[1:]:
                user, b_id = line.strip().split("|")
                if user == username:
                    borrowed_ids.append(b_id)
        except Exception as e:
            print("Borrowed Books Error:", e)
        return [b for b in self.get_all_books() if b.book_id in borrowed_ids]


# ----------------------------
# GUI APPLICATION
# ----------------------------
class App:

    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("550x600")

        self.user_system = UserSystem()
        self.lms = LMS()

        self.login_screen()

    # ---------------- LOGIN ----------------
    def login_screen(self):
        self.clear()
        tk.Label(self.root, text="Login", font=("Arial", 16)).pack(pady=10)
        tk.Label(self.root, text="Username").pack()
        self.username = tk.Entry(self.root)
        self.username.pack()
        tk.Label(self.root, text="Password").pack()
        self.password = tk.Entry(self.root, show="*")
        self.password.pack()
        tk.Button(self.root, text="Login", command=self.login).pack(pady=5)
        tk.Button(self.root, text="Register", command=self.register).pack()

    def login(self):
        if self.user_system.login(self.username.get(), self.password.get()):
            messagebox.showinfo("Success", "Login Successful")
            self.main_menu()
        else:
            messagebox.showerror("Error", "Invalid Credentials")

    def register(self):
        if self.user_system.register(self.username.get(), self.password.get()):
            messagebox.showinfo("Success", "Registration Successful")
        else:
            messagebox.showerror("Error", "Username Already Exists")

    # ---------------- MAIN MENU ----------------
    def main_menu(self):
        self.clear()
        tk.Label(self.root, text="Library Menu", font=("Arial", 16)).pack(pady=10)
        tk.Button(self.root, text="Add Book", command=self.add_book_screen).pack(pady=5)
        tk.Button(self.root, text="Search Book", command=self.search_book).pack(pady=5)
        tk.Button(self.root, text="Remove Book", command=self.remove_book).pack(pady=5)
        tk.Button(self.root, text="Display Books", command=self.display_books).pack(pady=5)
        tk.Button(self.root, text="Borrow Book", command=self.borrow_book_screen).pack(pady=5)
        tk.Button(self.root, text="Return Book", command=self.return_book_screen).pack(pady=5)
        tk.Button(self.root, text="My Borrowed Books", command=self.view_borrowed_books).pack(pady=5)
        tk.Button(self.root, text="Logout", command=self.login_screen).pack(pady=5)

    # ---------------- ADD BOOK ----------------
    def add_book_screen(self):
        self.clear()
        tk.Label(self.root, text="Add Book", font=("Arial", 16)).pack(pady=10)
        tk.Label(self.root, text="Name").pack()
        self.name = tk.Entry(self.root)
        self.name.pack()
        tk.Label(self.root, text="Author").pack()
        self.author = tk.Entry(self.root)
        self.author.pack()
        tk.Label(self.root, text="Pages").pack()
        self.pages = tk.Entry(self.root)
        self.pages.pack()
        tk.Label(self.root, text="Price").pack()
        self.price = tk.Entry(self.root)
        self.price.pack()
        tk.Label(self.root, text="Size (optional for Ebook)").pack()
        self.size = tk.Entry(self.root)
        self.size.pack()
        tk.Button(self.root, text="Submit", command=self.add_book).pack(pady=5)
        tk.Button(self.root, text="Back", command=self.main_menu).pack()

    def add_book(self):
        try:
            pages = int(self.pages.get())
            price = float(self.price.get())
            size = self.size.get()
            book_id = self.lms.generate_new_id()
            if size:
                book = Ebook(book_id, self.name.get(), self.author.get(), pages, price, size)
            else:
                book = Book(book_id, self.name.get(), self.author.get(), pages, price)
            if self.lms.add_book(book):
                messagebox.showinfo("Success", "Book Added")
            else:
                messagebox.showerror("Error", "Book with same Name and Author already exists")
        except ValueError:
            messagebox.showerror("Error", "Pages must be integer and Price must be number")

    # ---------------- SEARCH ----------------
    def search_book(self):
        name = simpledialog.askstring("Search", "Enter Book Name")
        book = self.lms.search_book_by_name(name)
        if book:
            messagebox.showinfo("Book Found", book.display_info())
        else:
            messagebox.showerror("Not Found", "Book not found")

    # ---------------- REMOVE ----------------
    def remove_book(self):
        book_id = simpledialog.askstring("Remove", "Enter Book ID")
        if self.lms.remove_book(book_id):
            messagebox.showinfo("Success", "Book Removed")
        else:
            messagebox.showerror("Error", "Book not found")

    # ---------------- DISPLAY ----------------
    def display_books(self):
        books = self.lms.get_all_books()
        if not books:
            messagebox.showinfo("Books", "No books available")
            return
        result = ""
        for book in books:
            result += book.display_info() + "\n"
        messagebox.showinfo("All Books", result)

    # ---------------- BORROW ----------------
    def borrow_book_screen(self):
        book_id = simpledialog.askstring("Borrow", "Enter Book ID to borrow")
        result = self.lms.borrow_book(self.username.get(), book_id)
        if result == "Success":
            messagebox.showinfo("Success", "Book Borrowed")
        else:
            messagebox.showerror("Error", result)

    # ---------------- RETURN ----------------
    def return_book_screen(self):
        book_id = simpledialog.askstring("Return", "Enter Book ID to return")
        if self.lms.return_book(self.username.get(), book_id):
            messagebox.showinfo("Success", "Book Returned")
        else:
            messagebox.showerror("Error", "Book not found or not borrowed by you")

    # ---------------- VIEW BORROWED ----------------
    def view_borrowed_books(self):
        books = self.lms.get_user_borrowed_books(self.username.get())
        if not books:
            messagebox.showinfo("Borrowed Books", "No books borrowed")
            return
        result = ""
        for book in books:
            result += book.display_info() + "\n"
        messagebox.showinfo("My Borrowed Books", result)

    # ---------------- UTILITY ----------------
    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()


# ----------------------------
# RUN APPLICATION
# ----------------------------
root = tk.Tk()
app = App(root)
root.mainloop()

#checking
#lets start branching now 
# it allows multiple people to work on the same codebase without conflicts. Each branch can have its own set of changes, and you can merge them back into the main branch when ready.
