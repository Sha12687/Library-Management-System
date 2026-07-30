from models.book import Book
class Member:
    
    def __init__(self, member_id: int, name: str):
        self.member_id=member_id
        self.name=name
        self.borrowed_books: list[Book] = []
        self.balance = 0
    
    def borrow_book(self,book:Book):
        if book.borrow():
            self.borrowed_books.append(book)
            
    
    def return_book(self,book:Book):
        if book in self.borrowed_books:
          if book.return_book():
            self.borrowed_books.remove(book)
        else :
             print("This member has not borrowed this book.")
    
    def view_borrowed_book(self):
        if (not self.borrowed_books):
            print("No books borrowed.")
        for book in self.borrowed_books:
            book.display()
    
    def __eq__(self,other):
        if not isinstance(other,Member):
            return False
        return self.member_id==other.member_id
    
    def pay_fee(self, amount):
        self.balance += amount
    
    def display(self):
       print(f"Member Id: {self.member_id}")
       print(f"Name: {self.name}")
       print(f"Balance: {self.balance}")
        
    def update_member(self ,member_id: int, name: str):
        self.member_id=member_id
        self.name=name
    
    def to_dict(self):
        return {
        "member_id": self.member_id,
        "name": self.name,
        "balance": self.balance,
        "borrowed_books": [
            book.isbn for book in self.borrowed_books
        ]
    }
    @classmethod
    def from_dict(cls,data,books):
       member = cls(
           data["member_id"],
           data["name"],
       )
       # Loop through every ISBN in data["borrowed_books"]
       # Find the matching Book object from books
       # Append it to member.borrowed_books
       for isbn in data["borrowed_books"]:
           for book in books:
               if isbn == book.isbn:
                   member.borrowed_books.append(book)           
       member.balance = data["balance"]
       return member