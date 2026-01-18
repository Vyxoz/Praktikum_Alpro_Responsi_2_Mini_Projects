import os
from Perpustakaan import Library

book_list = Library()

def getUserInput(options : tuple):
    while True:
        try :
            print(f"\r\033[A\033[2K", end='')
            userInput = int(input("Select an option: "))
            print()
            if userInput in options:
                break
            else:
                print(f"\r\033[A\033[2KInvalid number. Please enter a number between 1 and {len(options)}.", end='')
        except ValueError:
            print("\r\033[2KInvalid input. Please enter a valid number.", end='')
    return userInput

def main_menu():
    _ = os.system('cls')
    print("Welcome to the Library")
    print()
    print("1. Add Book")
    print("2. Book List")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Quit Application")
    print()
    print()
    inputUser = getUserInput((1, 2, 3, 4, 5, 6))
    if inputUser == 1:
        add_book()
    elif inputUser == 2:
        check_books()
    elif inputUser == 3:
        search_book()
    elif inputUser == 4:
        book_transaction(True)
    elif inputUser == 5:
        book_transaction(False)
    else:
        exit()

def add_book():
    _ = os.system('cls')
    kode = input("Enter book code: ")
    judul = input("Enter book title: ")
    pengarang = input("Enter book author: ")

    _ = os.system('cls')
    book_list.add_book(kode, judul, pengarang)
    print()
    print("1. Add Another Book")
    print("2. Return to Main Menu")
    print("3. Quit Application")
    print()
    print()
    userInput = getUserInput((1, 2, 3))
    if userInput == 1:
        add_book()
    elif userInput == 2:
        main_menu()
    else:
        exit()

def check_books():
    _ = os.system('cls')
    book_list.list_books()

    print()
    print("1. Return to Main Menu")
    print("2. Quit Application")
    print()
    print()
    userInput = getUserInput((1, 2))
    if userInput == 1:
        main_menu()
    else:
        exit()

def search_book():
    _ = os.system('cls')
    
    print("Search Book by:")
    print()
    print("1. Book Code")
    print("2. Book Title")
    print("3. Return to Main Menu")
    print()
    print()
    userInput = getUserInput((1, 2, 3))

    if  userInput == 1:
        code = input("Enter book code: ")
        kode, buku = next(iter(book_list.search_book_by_code(code, True).items()), (None, None)) \
            if book_list.search_book_by_code(code, True) else (None, None)
    elif userInput == 2:
        title = input("Enter book title: ")
        kode, buku = next(iter(book_list.search_book_by_title(title, False).items()), (None, None)) \
            if book_list.search_book_by_code(code, True) else (None, None)
    else:
        main_menu()
        return
    
    _ = os.system('cls')
    if buku:
        status = "Available" if buku.status else "Borrowed"
        print(f'Code: {kode}, Title: {buku.judul}, Author: {buku.pengarang}, Status: {status}')
    else:
        print("Book not found.")

    print()
    print("1. Return to Main Menu")
    print("2. Quit Application")
    print()
    print()
    userInput = getUserInput((1, 2))
    if userInput == 1:
        main_menu()
    else:
        exit()

def book_transaction(borrow:bool):
    _ = os.system('cls')

    while True:
        if borrow:
            code = input("Enter book code to borrow: ")
        else:
            code = input("Enter book code to return: ")

        buku = next(iter(book_list.search_book_by_code(code, True).values()), None)\
            if book_list.search_book_by_code(code, True) else None

        if buku:
            if buku.status:
                if borrow:
                    buku.status = False
                    print(f'You have borrowed "{buku.judul}".')
                else:
                    print(f'You cannot return "{buku.judul}" as it is currently not borrowed.')
            else:
                if borrow:
                    print(f'You already borrowed "{buku.judul}".')
                else:
                    buku.status = True
                    print(f'You have returned "{buku.judul}".')
        else:
            print("Book not found.")
        break

    print()
    print("1. Borrow Book")
    print("2. Return Book")
    print("3. Return to Main Menu")
    print("4. Quit Application")
    print()
    print()
    userInput = getUserInput((1, 2, 3))
    if userInput == 1:
        book_transaction(True)
    elif userInput == 2:
        book_transaction(False)
    elif userInput == 3:
        main_menu()
    else:
        exit()

main_menu()