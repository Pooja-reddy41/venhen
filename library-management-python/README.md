# Library Management - Python (Simple OOP Implementation)

## Overview
A simple, console-based library management system implemented with Python OOP concepts.
Features:
- Add / update / remove books
- Add / update / remove borrowers
- Borrow and return books (with due dates)
- Search books by title, author, genre
- List overdue books for a borrower

## Requirements
- Python 3.8+

## Project structure
```
library-management-python/
├── src/
│   ├── book.py
│   ├── borrower.py
│   ├── library.py
├── main.py
└── README.md
```

## How to run
1. Clone the repository or download the project.
2. From the project root run:
   ```
   python main.py
   ```
3. Use the console menu to interact with the system.

## Notes
- This project uses in-memory data structures (lists). For production, swap to a database.
- Loan period defaults to 14 days but can be changed in the Library class.
