class Buku():
    def __init__(self, judul, pengarang, status:bool = False):
        self.judul = judul
        self.pengarang = pengarang
        self.status = status

class Library():
    def __init__(self):
        self.book_list = {}

    def check_book(self, kode):
        for book in self.book_list:
            if book == kode:
                return True
        return False

    def add_book(self, kode, judul, pengarang):
        if self.check_book(kode):
            print(f'Book with code "{kode}" already exists in the library.')
            return
        new_book = Buku(judul, pengarang, True)
        self.book_list.update({kode: new_book})
        print(f'Book "{judul}" by {pengarang} added to the library.')

    def list_books(self):
        for kode, book in self.book_list.items():
            status = "Available" if book.status else "Borrowed"
            print(f'Code: {kode}, Title: {book.judul}, Author: {book.pengarang}, Status: {status}')

    def search_book_by_code(self, value, code:bool):
        if self.book_list == {}:
            return None
        if code:
            searched_books = next(({kode : book} for kode, book in self.book_list.items() if kode.lower() == value.lower()), None)
        else:
            searched_books = next(({kode : book} for kode, book in self.book_list.items() if book.judul.lower() == value.lower()), None)
        return searched_books