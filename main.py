from ops import books, save_books
def add(id):
    if id in books:
        print("Book already exists")
        return
    else:
        name = input("Enter book name: ")
        author = input("Enter book author: ")
        books[id] = {"name": name, "author": author, "status": "Available"}
        save_books()
        print("Book added")
        return


def issueBook(id):
    if id in books:
        if books[id]["status"] == "Available":
            books[id]["status"] = "Issued"
            save_books()
            print("Book issued")
            return
        else:
            print("Book not available")
            return
    else:
        print("Book doesn't exist")
        return

def updateBook(id):
    if id in books:
        name = input("Enter book name: ")
        author = input("Enter book author: ")
        status = input("Enter book status: ")
        books[id] = {"name": name, "author": author, "status": status}
        save_books()
        print("Book updated")
        return
    else:
        print("Book doesn't exist")
        return

def  delBook(id):
    if id in books:
        del books[id]
        save_books()
        return
    else:
        print("Book doesn't exist")

def searchBook(id):
    if id in books:
        print("Book found")
        print(books[id])
        return
    else:
        print("Book doesn't exist")
        return

def returnBooks(id):
    if id in books:
        if books[id]["status"] == "Issued":
            books[id]["status"] = "Available"
            print("Book returned")
        else:
            print("Book is already returned")
    else:
        print("Book doesn't exist")

def search_issued():
    flag = False
    for x in books:
        if books[x]["status"] == "Issued":
            flag = True
            print(books[x])
    if not flag:
        print("All books are available")

def search_available():
    flag = False
    for x in books:
        if books[x]["status"] == "Available":
            flag = True
            print(books[x])
    if not flag:
        print("All books are issued")


if __name__ == "__main__":
    while True:
        print("\n1 for adding books\n2 for issuing books\n3 for updating books\n4 for deleting books\n5 for searching books\n6 for returning books\n7 for search Issued\n8 for search Available\n9 for exit\n")
        choice = int(input("Enter your choice: "))
        if choice == 9:
            print("Turning off")
            break
        if choice in [1,2,3,4,5,6]:
            id = input("Enter book id: ")
            if choice == 1:
                add(id)
            elif choice == 2:
                issueBook(id)
            elif choice == 3:
                updateBook(id)
            elif choice == 4:
                delBook(id)
            elif choice == 5:
                searchBook(id)
            else:
                returnBooks(id)
        elif choice in [7,8]:
            if choice == 7:
                search_issued()
            else:
                search_available()
        else:
            print("Invalid choice")
            continue