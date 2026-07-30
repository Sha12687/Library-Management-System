from services.library_service import LibraryService
from services.json_service import JsonService
service = LibraryService()
while True:
    service.library.books=JsonService.load_book()
    service.library.members=JsonService.load_members()
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Remove Member")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Search Book")
    print("7. View Books")
    print("8. View Members")
    print("9. Update Book ")
    print("10. Update Member ")
    print("11. Delete Book")
    print("12. Exit")
    choice = input("Enter your choice: ")
    
    if choice == "1":
        service.add_book()
    elif choice == "2":
        service.register_member()

    elif choice == "3":
        service.remove_member()

    elif choice == "4":
        service.borrow_book()

    elif choice == "5":
        service.return_book()

    elif choice == "6":
        service.search_book()

    elif choice == "7":
        service.view_books()

    elif choice == "8":
        service.view_members()
    elif choice =="9":
        service.update_book()
    elif choice=="10":
        service.update_member()
    elif choice=="11":
        service.delete_book()
    elif choice == "12":
        print("Thank you for using Library Management System.")
        break

    else:
        print("Invalid choice.")