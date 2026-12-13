import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import date

DB_NAME = "library.db"


# ================= DATABASE =================

def get_connection():
    return sqlite3.connect(DB_NAME)


def setup_database():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            category TEXT,
            quantity INTEGER NOT NULL DEFAULT 1,
            available INTEGER NOT NULL DEFAULT 1
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT,
            email TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS issues (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER NOT NULL,
            member_id INTEGER NOT NULL,
            issue_date TEXT NOT NULL,
            return_date TEXT,
            status TEXT NOT NULL DEFAULT 'Issued',
            FOREIGN KEY(book_id) REFERENCES books(id),
            FOREIGN KEY(member_id) REFERENCES members(id)
        )
    """)

    conn.commit()
    conn.close()


# ================= MAIN APPLICATION =================

class LibraryApp:

    def __init__(self, root):

        self.root = root

        self.root.title("Library Management System")
        self.root.geometry("1200x720")
        self.root.minsize(1000, 650)
        self.root.configure(bg="#eef3f8")

        self.setup_style()
        self.create_header()
        self.create_sidebar()
        self.create_main_area()

        self.show_dashboard()


    # ================= STYLE =================

    def setup_style(self):

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground="#263238",
            rowheight=32,
            fieldbackground="white",
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#1976D2",
            foreground="white",
            font=("Segoe UI", 10, "bold"),
            padding=8
        )

        style.map(
            "Treeview",
            background=[("selected", "#90CAF9")],
            foreground=[("selected", "#102027")]
        )

        style.configure(
            "TEntry",
            padding=7,
            font=("Segoe UI", 10)
        )

        style.configure(
            "TCombobox",
            padding=7,
            font=("Segoe UI", 10)
        )


    # ================= HEADER =================

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg="#1565C0",
            height=75
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="📚  LIBRARY MANAGEMENT SYSTEM",
            bg="#1565C0",
            fg="white",
            font=("Segoe UI", 21, "bold")
        ).pack(
            side="left",
            padx=25
        )

        tk.Label(
            header,
            text="Manage Books • Members • Issues",
            bg="#1565C0",
            fg="#DCEEFF",
            font=("Segoe UI", 10)
        ).pack(
            side="right",
            padx=25
        )


    # ================= SIDEBAR =================

    def create_sidebar(self):

        self.sidebar = tk.Frame(
            self.root,
            bg="#0D47A1",
            width=210
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="MENU",
            bg="#0D47A1",
            fg="#BBDEFB",
            font=("Segoe UI", 10, "bold")
        ).pack(
            pady=(25, 10)
        )

        buttons = [

            ("🏠  Dashboard", self.show_dashboard),

            ("📚  Books", self.show_books),

            ("👥  Members", self.show_members),

            ("📖  Issue Book", self.show_issue),

            ("↩️  Return Book", self.show_return),

            ("📋  Issued Books", self.show_issued)

        ]

        for text, command in buttons:

            tk.Button(
                self.sidebar,
                text=text,
                command=command,
                bg="#0D47A1",
                fg="white",
                activebackground="#1976D2",
                activeforeground="white",
                relief="flat",
                anchor="w",
                padx=22,
                pady=12,
                font=("Segoe UI", 10, "bold"),
                cursor="hand2"
            ).pack(
                fill="x",
                padx=8,
                pady=2
            )

        tk.Label(
            self.sidebar,
            text="Library System\nv1.0",
            bg="#0D47A1",
            fg="#90CAF9",
            font=("Segoe UI", 9),
            justify="center"
        ).pack(
            side="bottom",
            pady=20
        )


    # ================= MAIN AREA =================

    def create_main_area(self):

        self.main = tk.Frame(
            self.root,
            bg="#eef3f8"
        )

        self.main.pack(
            side="right",
            fill="both",
            expand=True
        )


    def clear_main(self):

        for widget in self.main.winfo_children():
            widget.destroy()


    def page_title(self, title, subtitle=""):

        top = tk.Frame(
            self.main,
            bg="#eef3f8"
        )

        top.pack(
            fill="x",
            padx=25,
            pady=(22, 12)
        )

        tk.Label(
            top,
            text=title,
            bg="#eef3f8",
            fg="#17324D",
            font=("Segoe UI", 22, "bold")
        ).pack(
            anchor="w"
        )

        if subtitle:

            tk.Label(
                top,
                text=subtitle,
                bg="#eef3f8",
                fg="#607D8B",
                font=("Segoe UI", 10)
            ).pack(
                anchor="w",
                pady=(3, 0)
            )


    def make_button(
        self,
        parent,
        text,
        command,
        bg="#1976D2",
        width=14
    ):

        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg="white",
            activebackground=bg,
            activeforeground="white",
            relief="flat",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=8,
            width=width,
            cursor="hand2"
        )


    # ================= DASHBOARD =================

    def show_dashboard(self):

        self.clear_main()

        self.page_title(
            "Dashboard",
            "Welcome to your Library Management System"
        )

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT COUNT(*) FROM books")
        books = cur.fetchone()[0]

        cur.execute(
            "SELECT COALESCE(SUM(quantity), 0) FROM books"
        )

        total_copies = cur.fetchone()[0]

        cur.execute(
            "SELECT COALESCE(SUM(available), 0) FROM books"
        )

        available = cur.fetchone()[0]

        cur.execute(
            "SELECT COUNT(*) FROM members"
        )

        members = cur.fetchone()[0]

        cur.execute(
            "SELECT COUNT(*) FROM issues WHERE status='Issued'"
        )

        issued = cur.fetchone()[0]

        conn.close()

        cards_frame = tk.Frame(
            self.main,
            bg="#eef3f8"
        )

        cards_frame.pack(
            fill="x",
            padx=25,
            pady=10
        )

        cards = [

            ("📚", "Book Titles", books, "#1976D2"),

            ("📦", "Total Copies", total_copies, "#00897B"),

            ("✅", "Available", available, "#2E7D32"),

            ("👥", "Members", members, "#7B1FA2"),

            ("📖", "Issued", issued, "#EF6C00")

        ]

        for icon, label, value, color in cards:

            card = tk.Frame(
                cards_frame,
                bg="white",
                highlightbackground="#d5dde5",
                highlightthickness=1
            )

            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=6
            )

            tk.Label(
                card,
                text=icon,
                bg="white",
                fg=color,
                font=("Segoe UI Emoji", 25)
            ).pack(
                pady=(18, 3)
            )

            tk.Label(
                card,
                text=str(value),
                bg="white",
                fg="#263238",
                font=("Segoe UI", 24, "bold")
            ).pack()

            tk.Label(
                card,
                text=label,
                bg="white",
                fg="#78909C",
                font=("Segoe UI", 10)
            ).pack(
                pady=(0, 18)
            )


        quick = tk.Frame(
            self.main,
            bg="white",
            highlightbackground="#d5dde5",
            highlightthickness=1
        )

        quick.pack(
            fill="x",
            padx=31,
            pady=25
        )

        tk.Label(
            quick,
            text="Quick Actions",
            bg="white",
            fg="#17324D",
            font=("Segoe UI", 15, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=(18, 12)
        )

        action_frame = tk.Frame(
            quick,
            bg="white"
        )

        action_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 20)
        )

        self.make_button(
            action_frame,
            "➕ Add Book",
            self.show_books,
            "#1976D2"
        ).pack(
            side="left",
            padx=(0, 10)
        )

        self.make_button(
            action_frame,
            "👤 Add Member",
            self.show_members,
            "#7B1FA2"
        ).pack(
            side="left",
            padx=10
        )

        self.make_button(
            action_frame,
            "📖 Issue Book",
            self.show_issue,
            "#EF6C00"
        ).pack(
            side="left",
            padx=10
        )

        self.make_button(
            action_frame,
            "↩ Return Book",
            self.show_return,
            "#00897B"
        ).pack(
            side="left",
            padx=10
        )

        info = tk.Frame(
            self.main,
            bg="#E3F2FD"
        )

        info.pack(
            fill="x",
            padx=31
        )

        tk.Label(
            info,
            text="Tip: Start by adding books and members, then use Issue Book to lend a book.",
            bg="#E3F2FD",
            fg="#1565C0",
            font=("Segoe UI", 10, "bold"),
            padx=15,
            pady=13
        ).pack(
            anchor="w"
        )


    # ================= BOOKS =================

    def show_books(self):

        self.clear_main()

        self.page_title(
            "Books",
            "Add, view and delete books"
        )

        form = tk.Frame(
            self.main,
            bg="white",
            highlightbackground="#d5dde5",
            highlightthickness=1
        )

        form.pack(
            fill="x",
            padx=25,
            pady=5
        )

        tk.Label(
            form,
            text="Book Title",
            bg="white",
            fg="#455A64",
            font=("Segoe UI", 10, "bold")
        ).grid(
            row=0,
            column=0,
            padx=15,
            pady=(15, 5),
            sticky="w"
        )

        tk.Label(
            form,
            text="Author",
            bg="white",
            fg="#455A64",
            font=("Segoe UI", 10, "bold")
        ).grid(
            row=0,
            column=1,
            padx=15,
            pady=(15, 5),
            sticky="w"
        )

        tk.Label(
            form,
            text="Category",
            bg="white",
            fg="#455A64",
            font=("Segoe UI", 10, "bold")
        ).grid(
            row=0,
            column=2,
            padx=15,
            pady=(15, 5),
            sticky="w"
        )

        tk.Label(
            form,
            text="Quantity",
            bg="white",
            fg="#455A64",
            font=("Segoe UI", 10, "bold")
        ).grid(
            row=0,
            column=3,
            padx=15,
            pady=(15, 5),
            sticky="w"
        )

        self.book_title = ttk.Entry(
            form,
            width=25
        )

        self.book_author = ttk.Entry(
            form,
            width=22
        )

        self.book_category = ttk.Entry(
            form,
            width=18
        )

        self.book_quantity = ttk.Entry(
            form,
            width=10
        )

        self.book_title.grid(
            row=1,
            column=0,
            padx=15,
            pady=(0, 15)
        )

        self.book_author.grid(
            row=1,
            column=1,
            padx=15,
            pady=(0, 15)
        )

        self.book_category.grid(
            row=1,
            column=2,
            padx=15,
            pady=(0, 15)
        )

        self.book_quantity.grid(
            row=1,
            column=3,
            padx=15,
            pady=(0, 15)
        )

        self.make_button(
            form,
            "➕ Add Book",
            self.add_book,
            "#1976D2",
            12
        ).grid(
            row=1,
            column=4,
            padx=15,
            pady=(0, 15)
        )

        self.make_button(
            form,
            "🗑 Delete Selected",
            self.delete_book,
            "#D32F2F",
            15
        ).grid(
            row=1,
            column=5,
            padx=15,
            pady=(0, 15)
        )

        table_frame = tk.Frame(
            self.main,
            bg="white"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        columns = (
            "id",
            "title",
            "author",
            "category",
            "quantity",
            "available"
        )

        self.books_tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        headings = {

            "id": "ID",

            "title": "Book Title",

            "author": "Author",

            "category": "Category",

            "quantity": "Quantity",

            "available": "Available"

        }

        widths = {

            "id": 55,

            "title": 250,

            "author": 190,

            "category": 130,

            "quantity": 90,

            "available": 90

        }

        for col in columns:

            self.books_tree.heading(
                col,
                text=headings[col]
            )

            self.books_tree.column(
                col,
                width=widths[col],
                anchor="center"
                if col in (
                    "id",
                    "quantity",
                    "available"
                )
                else "w"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.books_tree.yview
        )

        self.books_tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.books_tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.refresh_books()


    def add_book(self):

        title = self.book_title.get().strip()
        author = self.book_author.get().strip()
        category = self.book_category.get().strip()
        quantity_text = self.book_quantity.get().strip()

        if not title or not author or not quantity_text:

            messagebox.showwarning(
                "Missing Information",
                "Please enter title, author and quantity."
            )

            return

        try:

            quantity = int(quantity_text)

            if quantity <= 0:
                raise ValueError

        except ValueError:

            messagebox.showerror(
                "Invalid Quantity",
                "Quantity must be a positive whole number."
            )

            return

        conn = get_connection()

        conn.execute(
            """
            INSERT INTO books
            (title, author, category, quantity, available)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                title,
                author,
                category,
                quantity,
                quantity
            )
        )

        conn.commit()
        conn.close()

        self.book_title.delete(0, tk.END)
        self.book_author.delete(0, tk.END)
        self.book_category.delete(0, tk.END)
        self.book_quantity.delete(0, tk.END)

        self.refresh_books()

        messagebox.showinfo(
            "Success",
            "Book added successfully."
        )


    def delete_book(self):

        selected = self.books_tree.selection()

        if not selected:

            messagebox.showwarning(
                "Select Book",
                "Please select a book from the table."
            )

            return

        item = self.books_tree.item(
            selected[0]
        )

        book_id = item["values"][0]

        conn = get_connection()

        cur = conn.cursor()

        cur.execute(
            """
            SELECT COUNT(*)
            FROM issues
            WHERE book_id=?
            AND status='Issued'
            """,
            (book_id,)
        )

        active_issue = cur.fetchone()[0]

        if active_issue:

            conn.close()

            messagebox.showerror(
                "Cannot Delete",
                "This book is currently issued. Return it first."
            )

            return

        cur.execute(
            "DELETE FROM books WHERE id=?",
            (book_id,)
        )

        conn.commit()
        conn.close()

        self.refresh_books()

        messagebox.showinfo(
            "Deleted",
            "Book deleted successfully."
        )


    def refresh_books(self):

        for item in self.books_tree.get_children():
            self.books_tree.delete(item)

        conn = get_connection()

        rows = conn.execute(
            """
            SELECT id,
                   title,
                   author,
                   category,
                   quantity,
                   available
            FROM books
            ORDER BY id DESC
            """
        ).fetchall()

        conn.close()

        for row in rows:

            self.books_tree.insert(
                "",
                "end",
                values=row
            )


    # ================= MEMBERS =================

    def show_members(self):

        self.clear_main()

        self.page_title(
            "Members",
            "Add and manage library members"
        )

        form = tk.Frame(
            self.main,
            bg="white",
            highlightbackground="#d5dde5",
            highlightthickness=1
        )

        form.pack(
            fill="x",
            padx=25,
            pady=5
        )

        labels = [
            "Name",
            "Phone",
            "Email"
        ]

        for i, text in enumerate(labels):

            tk.Label(
                form,
                text=text,
                bg="white",
                fg="#455A64",
                font=("Segoe UI", 10, "bold")
            ).grid(
                row=0,
                column=i,
                padx=15,
                pady=(15, 5),
                sticky="w"
            )

        self.member_name = ttk.Entry(
            form,
            width=28
        )

        self.member_phone = ttk.Entry(
            form,
            width=20
        )

        self.member_email = ttk.Entry(
            form,
            width=28
        )

        self.member_name.grid(
            row=1,
            column=0,
            padx=15,
            pady=(0, 15)
        )

        self.member_phone.grid(
            row=1,
            column=1,
            padx=15,
            pady=(0, 15)
        )

        self.member_email.grid(
            row=1,
            column=2,
            padx=15,
            pady=(0, 15)
        )

        self.make_button(
            form,
            "➕ Add Member",
            self.add_member,
            "#7B1FA2",
            13
        ).grid(
            row=1,
            column=3,
            padx=15,
            pady=(0, 15)
        )

        self.make_button(
            form,
            "🗑 Delete Selected",
            self.delete_member,
            "#D32F2F",
            15
        ).grid(
            row=1,
            column=4,
            padx=15,
            pady=(0, 15)
        )

        table_frame = tk.Frame(
            self.main,
            bg="white"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        columns = (
            "id",
            "name",
            "phone",
            "email"
        )

        self.members_tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        headings = {

            "id": "ID",

            "name": "Name",

            "phone": "Phone",

            "email": "Email"

        }

        widths = {

            "id": 60,

            "name": 250,

            "phone": 180,

            "email": 300

        }

        for col in columns:

            self.members_tree.heading(
                col,
                text=headings[col]
            )

            self.members_tree.column(
                col,
                width=widths[col],
                anchor="center"
                if col == "id"
                else "w"
            )

        self.members_tree.pack(
            fill="both",
            expand=True
        )

        self.refresh_members()


    def add_member(self):

        name = self.member_name.get().strip()

        phone = self.member_phone.get().strip()

        email = self.member_email.get().strip()

        if not name:

            messagebox.showwarning(
                "Missing Information",
                "Please enter member name."
            )

            return

        conn = get_connection()

        conn.execute(
            """
            INSERT INTO members
            (name, phone, email)
            VALUES (?, ?, ?)
            """,
            (
                name,
                phone,
                email
            )
        )

        conn.commit()
        conn.close()

        self.member_name.delete(
            0,
            tk.END
        )

        self.member_phone.delete(
            0,
            tk.END
        )

        self.member_email.delete(
            0,
            tk.END
        )

        self.refresh_members()

        messagebox.showinfo(
            "Success",
            "Member added successfully."
        )


    def delete_member(self):

        selected = self.members_tree.selection()

        if not selected:

            messagebox.showwarning(
                "Select Member",
                "Please select a member."
            )

            return

        member_id = self.members_tree.item(
            selected[0]
        )["values"][0]

        conn = get_connection()

        cur = conn.cursor()

        cur.execute(
            """
            SELECT COUNT(*)
            FROM issues
            WHERE member_id=?
            AND status='Issued'
            """,
            (member_id,)
        )

        active_issue = cur.fetchone()[0]

        if active_issue:

            conn.close()

            messagebox.showerror(
                "Cannot Delete",
                "This member has an issued book. Return it first."
            )

            return

        cur.execute(
            "DELETE FROM members WHERE id=?",
            (member_id,)
        )

        conn.commit()
        conn.close()

        self.refresh_members()

        messagebox.showinfo(
            "Deleted",
            "Member deleted successfully."
        )


    def refresh_members(self):

        for item in self.members_tree.get_children():
            self.members_tree.delete(item)

        conn = get_connection()

        rows = conn.execute(
            """
            SELECT id,
                   name,
                   phone,
                   email
            FROM members
            ORDER BY id DESC
            """
        ).fetchall()

        conn.close()

        for row in rows:

            self.members_tree.insert(
                "",
                "end",
                values=row
            )


    # ================= ISSUE BOOK =================

    def show_issue(self):

        self.clear_main()

        self.page_title(
            "Issue Book",
            "Lend an available book to a member"
        )

        box = tk.Frame(
            self.main,
            bg="white",
            highlightbackground="#d5dde5",
            highlightthickness=1
        )

        box.pack(
            fill="x",
            padx=25,
            pady=10
        )

        conn = get_connection()

        books = conn.execute(
            """
            SELECT id,
                   title,
                   available
            FROM books
            WHERE available > 0
            ORDER BY title
            """
        ).fetchall()

        members = conn.execute(
            """
            SELECT id,
                   name
            FROM members
            ORDER BY name
            """
        ).fetchall()

        conn.close()

        self.issue_books = books
        self.issue_members = members

        tk.Label(
            box,
            text="Select Book",
            bg="white",
            fg="#455A64",
            font=("Segoe UI", 10, "bold")
        ).grid(
            row=0,
            column=0,
            padx=20,
            pady=(25, 5),
            sticky="w"
        )

        tk.Label(
            box,
            text="Select Member",
            bg="white",
            fg="#455A64",
            font=("Segoe UI", 10, "bold")
        ).grid(
            row=0,
            column=1,
            padx=20,
            pady=(25, 5),
            sticky="w"
        )

        book_values = [

            f"{b[0]} - {b[1]} (Available: {b[2]})"

            for b in books

        ]

        member_values = [

            f"{m[0]} - {m[1]}"

            for m in members

        ]

        self.issue_book_combo = ttk.Combobox(
            box,
            values=book_values,
            state="readonly",
            width=40
        )

        self.issue_member_combo = ttk.Combobox(
            box,
            values=member_values,
            state="readonly",
            width=30
        )

        self.issue_book_combo.grid(
            row=1,
            column=0,
            padx=20,
            pady=(0, 25)
        )

        self.issue_member_combo.grid(
            row=1,
            column=1,
            padx=20,
            pady=(0, 25)
        )

        self.make_button(
            box,
            "📖 Issue Book",
            self.issue_book,
            "#EF6C00",
            15
        ).grid(
            row=1,
            column=2,
            padx=20,
            pady=(0, 25)
        )

        if not books:

            tk.Label(
                self.main,
                text="No available books. Add books or return an issued book first.",
                bg="#FFF3E0",
                fg="#E65100",
                font=("Segoe UI", 11, "bold"),
                padx=15,
                pady=15
            ).pack(
                fill="x",
                padx=25,
                pady=10
            )

        if not members:

            tk.Label(
                self.main,
                text="No members found. Add a member first.",
                bg="#F3E5F5",
                fg="#6A1B9A",
                font=("Segoe UI", 11, "bold"),
                padx=15,
                pady=15
            ).pack(
                fill="x",
                padx=25,
                pady=10
            )


    def issue_book(self):

        if not self.issue_books or not self.issue_members:

            messagebox.showwarning(
                "Cannot Issue",
                "You need at least one available book and one member."
            )

            return

        book_selection = self.issue_book_combo.get()

        member_selection = self.issue_member_combo.get()

        if not book_selection or not member_selection:

            messagebox.showwarning(
                "Select Details",
                "Please select both a book and a member."
            )

            return

        book_id = int(
            book_selection.split(" - ")[0]
        )

        member_id = int(
            member_selection.split(" - ")[0]
        )

        conn = get_connection()

        cur = conn.cursor()

        cur.execute(
            """
            SELECT available
            FROM books
            WHERE id=?
            """,
            (book_id,)
        )

        available = cur.fetchone()[0]

        if available <= 0:

            conn.close()

            messagebox.showerror(
                "Unavailable",
                "This book is no longer available."
            )

            self.show_issue()

            return

        cur.execute(
            """
            INSERT INTO issues
            (book_id, member_id, issue_date, status)
            VALUES (?, ?, ?, 'Issued')
            """,
            (
                book_id,
                member_id,
                date.today().isoformat()
            )
        )

        cur.execute(
            """
            UPDATE books
            SET available = available - 1
            WHERE id=?
            """,
            (book_id,)
        )

        conn.commit()

        conn.close()

        messagebox.showinfo(
            "Success",
            "Book issued successfully."
        )

        self.show_issue()


    # ================= RETURN BOOK =================

    def show_return(self):

        self.clear_main()

        self.page_title(
            "Return Book",
            "Select an issued book and mark it as returned"
        )

        table_frame = tk.Frame(
            self.main,
            bg="white"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        columns = (
            "id",
            "book",
            "member",
            "issue_date",
            "status"
        )

        self.return_tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        headings = {

            "id": "Issue ID",

            "book": "Book",

            "member": "Member",

            "issue_date": "Issue Date",

            "status": "Status"

        }

        widths = {

            "id": 80,

            "book": 300,

            "member": 250,

            "issue_date": 150,

            "status": 120

        }

        for col in columns:

            self.return_tree.heading(
                col,
                text=headings[col]
            )

            self.return_tree.column(
                col,
                width=widths[col],
                anchor="center"
                if col in (
                    "id",
                    "issue_date",
                    "status"
                )
                else "w"
            )

        self.return_tree.pack(
            fill="both",
            expand=True
        )

        bottom = tk.Frame(
            self.main,
            bg="#eef3f8"
        )

        bottom.pack(
            fill="x",
            padx=25,
            pady=(0, 15)
        )

        self.make_button(
            bottom,
            "↩ Return Selected Book",
            self.return_book,
            "#00897B",
            20
        ).pack(
            side="right"
        )

        self.refresh_return_table()


    def refresh_return_table(self):

        for item in self.return_tree.get_children():
            self.return_tree.delete(item)

        conn = get_connection()

        rows = conn.execute(
            """
            SELECT
                issues.id,
                books.title,
                members.name,
                issues.issue_date,
                issues.status

            FROM issues

            JOIN books
            ON issues.book_id = books.id

            JOIN members
            ON issues.member_id = members.id

            WHERE issues.status='Issued'

            ORDER BY issues.id DESC
            """
        ).fetchall()

        conn.close()

        for row in rows:

            self.return_tree.insert(
                "",
                "end",
                values=row
            )


    def return_book(self):

        selected = self.return_tree.selection()

        if not selected:

            messagebox.showwarning(
                "Select Issue",
                "Please select an issued book."
            )

            return

        issue_id = self.return_tree.item(
            selected[0]
        )["values"][0]

        conn = get_connection()

        cur = conn.cursor()

        cur.execute(
            """
            SELECT book_id
            FROM issues
            WHERE id=?
            AND status='Issued'
            """,
            (issue_id,)
        )

        result = cur.fetchone()

        if not result:

            conn.close()

            messagebox.showerror(
                "Error",
                "This issue record is no longer active."
            )

            self.refresh_return_table()

            return

        book_id = result[0]

        cur.execute(
            """
            UPDATE issues
            SET return_date=?,
                status='Returned'
            WHERE id=?
            """,
            (
                date.today().isoformat(),
                issue_id
            )
        )

        cur.execute(
            """
            UPDATE books
            SET available = available + 1
            WHERE id=?
            """,
            (book_id,)
        )

        conn.commit()

        conn.close()

        messagebox.showinfo(
            "Success",
            "Book returned successfully."
        )

        self.refresh_return_table()


    # ================= ISSUED BOOKS =================

    def show_issued(self):

        self.clear_main()

        self.page_title(
            "Issued Books",
            "History of issued and returned books"
        )

        table_frame = tk.Frame(
            self.main,
            bg="white"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        columns = (
            "id",
            "book",
            "member",
            "issue_date",
            "return_date",
            "status"
        )

        tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        headings = {

            "id": "ID",

            "book": "Book",

            "member": "Member",

            "issue_date": "Issue Date",

            "return_date": "Return Date",

            "status": "Status"

        }

        widths = {

            "id": 60,

            "book": 280,

            "member": 240,

            "issue_date": 130,

            "return_date": 130,

            "status": 120

        }

        for col in columns:

            tree.heading(
                col,
                text=headings[col]
            )

            tree.column(
                col,
                width=widths[col],
                anchor="center"
                if col in (
                    "id",
                    "issue_date",
                    "return_date",
                    "status"
                )
                else "w"
            )

        tree.pack(
            fill="both",
            expand=True
        )

        conn = get_connection()

        rows = conn.execute(
            """
            SELECT
                issues.id,
                books.title,
                members.name,
                issues.issue_date,
                COALESCE(
                    issues.return_date,
                    '-'
                ),
                issues.status

            FROM issues

            JOIN books
            ON issues.book_id = books.id

            JOIN members
            ON issues.member_id = members.id

            ORDER BY issues.id DESC
            """
        ).fetchall()

        conn.close()

        for row in rows:

            tree.insert(
                "",
                "end",
                values=row
            )


# ================= START PROGRAM =================

if __name__ == "__main__":

    setup_database()

    root = tk.Tk()

    app = LibraryApp(root)

    root.mainloop()