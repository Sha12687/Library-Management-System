
class Library:

    def __init__(self):
        self.books = []
        self.members = []
    
    def add_book(self,book:Book):
        for book1 in self.books:
            if book1.isbn ==book.isbn:
                print("ISBN number is already present")
                return 
        self.books.append(book)  
        print("Book added successfully.")
        
    def get_book_by_isbn(self, isbn: str):
        
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None
    def get_member_by_id(self, member_id: int):
       
        for member in self.members:
            if member.member_id == member_id:
                return member
        return None

    def remove_book(self,book:Book):
        for book1 in self.books:
            if book==book1:
                if not book1.is_available:
                    print("Cannot remove a borrowed book.")
                    return
                self.books.remove(book1)
                print("Book removed successfully.")
                return
        print("Book not found.")
        
            
    def register_member(self,member:Member):
        for member1 in self.members:
            if member1==member:
                print("memebr ID is already present")
                return
        self.members.append(member)
        print("Member added successfully")
    
    def remove_member(self,member:Member):
        for member1 in self.members:
            if(member1==member):
                if len(member1.borrowed_books) !=0:
                    print("Member cannot be removed because they have borrowed books that have not yet been returned.")
                    return
                self.members.remove(member1)
                print("Member removed successfully.")
                return
        print("Member not found")                
    def search_book(self, book: Book):
        for book1 in self.books:
            if book1 == book:
               print(book1)
               return
        print("Book not found.")
    
    def collect_fee(self, member: Member, amount: float):
        member.pay_fee(amount)
        print(f"₹{amount} collected from {member.name}")
    
    