class Book :
    
    def __init__(self, title: str, author: str, isbn: str):
        self.title=title
        self.author=author
        self.isbn=isbn
        self.is_available=True 
    def borrow(self):
        if self.is_available:
            self.is_available=False
            print("Book borrowed successfully.")
            return True
        else:
            print("Book is already borrowed.")
            return False
        
    def return_book(self):
        if (self.is_available)==False:
            self.is_available=True
            print("Book returned successfully.")
            return True
        else:
            print("Book is not borrowed.")
            return False
    def __str__(self):
        return(
            f"Title   : {self.title}\n"
            f"Author  : {self.author}\n"
            f"isbn    : {self.isbn}\n"
            f"Available  : {'Yes' if self.is_available else 'No'}"
        )
        
    
    def __eq__(self,book:Book):
        if not isinstance(book,Book):
            return False
        return self.isbn ==book.isbn
    
    def update_book(self ,title: str, author: str):
        self.title=title
        self.author=author
    
    def to_dict(self):
        return{
            "title" : self.title,
            "author": self.author,
            "isbn" :self.isbn,
            "IsAvaliable":self.is_available
        }
        
    @classmethod
    def from_dict(cls, data):
        book = cls(
        data["title"],
        data["author"],
        data["isbn"]
    )
        book.is_available = data["IsAvaliable"]
        return book