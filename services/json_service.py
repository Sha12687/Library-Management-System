import json
from models.book import Book
from models.member import Member
class JsonService :
    @staticmethod
    def load_book():
        with open("data/books.json","r") as file:
           data= json.load(file)
        return  [Book.from_dict(book) for book in data]
    
    @staticmethod
    def save_books(books):
        data =[book.to_dict() for book in books]
        with open("data/books.json","w") as file:
            json.dump(data,file,indent=4)
    @staticmethod
    def load_members():
        with open("data/member.json","r") as file:
           data= json.load(file)
        books= JsonService.load_book()
        return  [Member.from_dict(member,books) for member in data]
    @staticmethod
    def save_members(members):
        data = [member.to_dict() for member in members]
        with open("data/member.json","w") as file:
            json.dump(data,file,indent=4)
    
    