from models.book import Book
from models.user import User
from services.library import LibraryService
from services.auth import AuthService
from services.storage import Storage
from utils.logger import Logger

# INIT
book_storage = Storage("books.json")
user_storage = Storage("users.json")

books = [Book.from_dict(b) for b in book_storage.load()]
users = [User.from_dict(u) for u in user_storage.load()]

# Default admin
if not users:
    users.append(User("admin", "admin"))

library = LibraryService(books, users)
auth = AuthService()

# CLI
while True:
    print("\n1.Login 2.Exit")
    choice = input(">> ")

    if choice == "1":
        name = input("Name: ")
        user = auth.login(users, name)

        if not user:
            print("User not found, creating...")
            user = User(name)
            users.append(user)

        Logger.log(f"{user.name} logged in")

        while True:
            print("\n1.View Books\n2.Search\n3.Borrow\n4.Return\n5.Add Book\n6.Logout")
            cmd = input(">> ")

            if cmd == "1":
                for b in books:
                    print(b)

            elif cmd == "2":
                k = input("Keyword: ")
                for b in library.search(k):
                    print(b)

            elif cmd == "3":
                bid = input("Book ID: ")
                print(library.borrow(user, bid))

            elif cmd == "4":
                bid = input("Book ID: ")
                print(library.return_book(user, bid))

            elif cmd == "5":
                if user.role != "admin":
                    print("Admin only")
                    continue
                t = input("Title: ")
                a = input("Author: ")
                c = input("Category: ")
                library.add_book(Book(t, a, c), user)

            elif cmd == "6":
                break

    else:
        break

# SAVE
book_storage.save([b.to_dict() for b in books])
user_storage.save([u.to_dict() for u in users])
