from models.library import Library
from models.book import Book
from models.member import Member
from services.json_service import JsonService
class LibraryService:
    def __init__(self):
        self.library=Library()
        
    def add_book(self):
        title = input("Enter Title: ")
        author = input("Enter Author: ")    
        Isbn =input ("Enter ISBN :")
        book = Book(title,author,Isbn)
        self.library.books=JsonService.load_book()
        self.library.add_book(book)
        JsonService.save_books(self.library.books)
        print("Book added successfully.")
        self.library.books.clear()
    

    def register_member(self):
        member_id=(int)(input("Enter memebr Id: "))
        name =input("Enter memebr name: ")
        member = Member(member_id,name) 
        # self.library.members=JsonService.load_members()
        self.library.register_member(member)
        JsonService.save_members(self.library.members)
        print("Member added successfully.")
        self.library.books.clear()
    def remove_member(self):
        member_id = int(input("Enter Member ID: "))
        # self.library.members=JsonService.load_members()
        member = self.library.get_member_by_id(member_id)
        if member is None:
            print("Member not found.")
            return
        self.library.remove_member(member)
        JsonService.save_members(self.library.members)
    
    def borrow_book(self):
        member_id=(int)(input("Enter memebr Id: "))
        isbn = input("Enter ISBN: ")
        member = self.library.get_member_by_id(member_id)
        book = self.library.get_book_by_isbn(isbn)
        if member is None:
            print("Member not found.")
            return
        if book  is None:
            print("Book not found.")
            return
        member.borrow_book(book)
        JsonService.save_members(self.library.members)
        JsonService.save_books(self.library.books)

    def return_book(self):
        member_id = int(input("Enter Member ID: "))
        isbn = input("Enter ISBN: ")
        member = self.library.get_member_by_id(member_id)
        book = self.library.get_book_by_isbn(isbn)
        if member is None:
            print("Member not found.")
            return
        if book  is None:
            print("Book not found.")
            return
        member.return_book(book)
        JsonService.save_members(self.library.members)
        JsonService.save_books(self.library.books)
    def search_book(self):
        isbn = input("Enter ISBN: ")
        book = self.library.get_book_by_isbn(isbn)
        if book is None:
            print("Book not found.")
            return
        print(book)
    
    def view_books(self):
        # self.library.books=JsonService.load_book()
        if not self.library.books:
            print("No books available.")
            return
        for book in self.library.books:
            print(book)

    def view_members(self):
        if not self.library.members:
            print("No members found.")
            return
        for member in self.library.members:
            print("-" * 40)
            print(f"Member ID : {member.member_id}")
            print(f"Name      : {member.name}")
            print(f"Balance   : {member.balance}")
            print("Borrowed Books:")
            if not member.borrowed_books:
                print("  None")
            else:
                for book in member.borrowed_books:
                    print(f"  ISBN   : {book.isbn}")
                    print(f"  Title  : {book.title}")
                    print(f"  Author : {book.author}")
                    print("  " + "-" * 20)
            
    def update_book(self):
        isbn = input("Enter ISBN: ")
        # self.library.books=JsonService.load_book()
        book= self.library.get_book_by_isbn(isbn)
        if book is None:
            print("Book not found")
            return
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        book.update_book(title,author)
        JsonService.save_books(self.library.books)
        print("Book updated successfully.")
        
    def delete_book(self):
        isbn = input("Enter ISBN: ")
        # self.library.books=JsonService.load_book()
        book= self.library.get_book_by_isbn(isbn)
        if book is None:
            print("Book not found")
            return
        self.library.books.remove(book)
        JsonService.save_books(self.library.books)
        print("Book updated successfully.")

    
    def update_member(self):
        member_id = int(input("Enter Member ID: "))
        # self.library.members=JsonService.load_members()
        member= self.library.get_member_by_id(member_id)
        if member is None:
            print("Member not found")
            return
        Name = input("Enter member Name: ")
        member.update_member(member_id, Name)
        JsonService.save_members(self.library.members)
        print("Member updated successfully.")
        
        
            
        
        
        

        