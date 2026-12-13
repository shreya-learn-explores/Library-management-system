# Library Management System

A desktop-based Library Management System built using **Python, Tkinter, and SQLite**. It provides a graphical interface to manage library books, members, book issuing, and returns.

## Features

- **Dashboard:** View book titles, total copies, available books, members, and currently issued books.
- **Book Management:** Add, view, and delete books.
- **Member Management:** Register, view, and delete library members.
- **Issue Books:** Issue available books to registered members.
- **Return Books:** Record book returns and automatically update availability.
- **Issued Books History:** View issued and returned book records.
- **SQLite Database:** Store books, members, and issue records locally.

## Technologies Used

- Python
- Tkinter – Graphical User Interface
- SQLite3 – Database Management
- ttk – GUI widgets and styling

## Project Structure

```text
library-management-system/
│
├── main.py
├── README.md
├── .gitignore
└── library.db  # Generated automatically
```

## Requirements

- Python 3.x
- Tkinter (usually included with standard Python installations)
- SQLite3 (included with Python)

No external Python packages are required.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/library-management-system.git
```

### 2. Navigate to the project directory

```bash
cd library-management-system
```

### 3. Run the application

```bash
python main.py
```

The application will automatically create the SQLite database (`library.db`) when it runs for the first time.

## Database

The application uses SQLite with three tables:

- **books:** Stores book details, quantities, and availability.
- **members:** Stores registered member information.
- **issues:** Stores book issuing dates, return dates, and issue status.

## Author

Created as a Python programming project to explore GUI development, database management, and application development using Tkinter and SQLite.

---

**If you like this project, feel free to explore the code and try it yourself!**
