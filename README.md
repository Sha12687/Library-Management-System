# 📚 Library Management System

A command-line **Library Management System** built using **Python Object-Oriented Programming (OOP)** and **JSON file storage**.

This project was developed as part of my Python for AI Engineers learning journey to practice software design, OOP principles, and data persistence.

---

# 🚀 Features

- 📖 Add new books
- 👤 Register members
- 🔍 Search books by ISBN
- 📚 View all books
- 📕 Borrow books
- 📗 Return books
- 👀 View borrowed books
- 💾 Save data to JSON
- 📂 Load data automatically from JSON
- 🏗️ Clean OOP architecture

---

# 🛠 Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- JSON
- File Handling

---

# 📁 Project Structure

```
Library_Management_System/
│
├── models/
│   ├── book.py
│   ├── member.py
│   └── library.py
│
├── services/
│   ├── library_service.py
│   └── json_service.py
│
├── data/
│   ├── books.json
│   └── members.json
│
├── main.py
└── README.md
```

---

# 🏛️ Architecture

```
                User
                  │
                  ▼
              main.py
                  │
                  ▼
         LibraryService
          │          │
          ▼          ▼
      Library    JsonService
       │
 ┌─────┴─────┐
 ▼           ▼
Book      Member
```

---

# 📦 Classes

## 📖 Book

Represents a single book in the library.

### Attributes

- Title
- Author
- ISBN
- Availability Status

### Methods

- borrow()
- return_book()
- display()
- to_dict()
- from_dict()

---

## 👤 Member

Represents a library member.

### Attributes

- Name
- Member ID
- Borrowed Books

### Methods

- borrow_book()
- return_book()
- view_borrowed_books()
- display()
- to_dict()
- from_dict()

---

## 🏛️ Library

Represents the complete library.

### Responsibilities

- Store books
- Store members
- Register members
- Add books
- Search books
- Manage library collections

---

## 💾 JsonService

Handles reading and writing data.

Responsibilities:

- Save books
- Load books
- Save members
- Load members

This keeps JSON logic separate from the business logic.

---

# 📚 OOP Concepts Used

- ✅ Classes & Objects
- ✅ Constructors (`__init__`)
- ✅ Instance Variables
- ✅ Methods
- ✅ Encapsulation
- ✅ Composition (HAS-A Relationship)
- ✅ Object References
- ✅ Serialization (`to_dict`)
- ✅ Deserialization (`from_dict`)
- ✅ Separation of Concerns

---

# 💡 Learning Outcomes

This project helped me understand:

- Designing software using OOP
- Thinking in objects instead of functions
- Class responsibilities
- HAS-A relationships (Composition)
- Multi-file Python projects
- JSON serialization
- Data persistence
- Software architecture basics

---

# ▶️ How to Run

Clone the repository:

```bash
git clone <repository-url>
```

Navigate into the project:

```bash
cd Library_Management_System
```

Run the application:

```bash
python main.py
```

---

# 🧪 Example Workflow

```
1. Add Book
2. Register Member
3. Borrow Book
4. Return Book
5. View Books
6. Save Data
7. Exit
```

After restarting the application, all books and members are restored automatically from the JSON files.

---

# 📈 Future Improvements

- Book Categories
- Due Date Tracking
- Fine Calculation
- Admin Login
- Search by Title/Author
- Unit Testing (unittest / pytest)
- Logging
- REST API using FastAPI
- SQLite Database
- Web Interface

---

# 🎯 Project Status

✅ Version 1 Completed

- Object-Oriented Design
- CRUD Operations
- Library Management

✅ Version 2 Completed

- JSON Persistence
- Multi-file Architecture
- Service Layer

---

# 📖 Author

**Shashant Chaudhary**

Python • AI Engineering • LLM Engineering

Currently learning:

- Python for AI Engineers
- APIs
- FastAPI
- LangChain
- RAG
- AI Agents
- LLM Engineering

---

# ⭐ Acknowledgement

This project was built as part of a structured Python learning roadmap focused on becoming an **LLM Engineer**, emphasizing clean software architecture, object-oriented programming, and practical project development.