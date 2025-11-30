import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

# File names for persistent storage
STUDENTS_FILE = "students.json"
BOOKS_FILE = "books.json"

# -----------------------------
# Data Model Classes
# -----------------------------
class User:
    def __init__(self, user_id, first_name, last_name, mobile):
        self.user_id = user_id
        self.first_name = first_name
        self.last_name = last_name
        self.mobile = mobile

class Student(User):
    def __init__(self, student_id, first_name, last_name, mobile):
        super().__init__(student_id, first_name, last_name, mobile)
        self.student_id = student_id

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "mobile": self.mobile
        }

class Book:
    def __init__(self, book_id, title, status, date, time):
        self.book_id = book_id
        self.title = title
        self.status = status
        self.date = date
        self.time = time

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "status": self.status,
            "date": self.date,
            "time": self.time
        }

# -----------------------------
# Data Persistence Functions
# -----------------------------
def load_data(file_name):
    if os.path.exists(file_name):
        with open(file_name, "r") as f:
            try:
                data = json.load(f)
            except Exception:
                data = []
            return data
    else:
        return []

def save_data(file_name, data):
    with open(file_name, "w") as f:
        json.dump(data, f, indent=4)

# Load existing data at startup
students = load_data(STUDENTS_FILE)
books = load_data(BOOKS_FILE)

def add_student(student):
    students.append(student.to_dict())
    save_data(STUDENTS_FILE, students)

def add_book(book):
    books.append(book.to_dict())
    save_data(BOOKS_FILE, books)

# -----------------------------
# Tkinter GUI Application
# -----------------------------
class LibraryApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Library Management System")
        self.geometry("700x550")
        self.create_widgets()

    def create_widgets(self):
        # Create a notebook (tabbed interface)
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(expand=1, fill="both")

        # ----- Tab 1: Add Student -----
        self.student_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.student_frame, text="Add Student")

        ttk.Label(self.student_frame, text="First Name:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.first_name_entry = ttk.Entry(self.student_frame)
        self.first_name_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(self.student_frame, text="Last Name:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.last_name_entry = ttk.Entry(self.student_frame)
        self.last_name_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(self.student_frame, text="Mobile Number:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.mobile_entry = ttk.Entry(self.student_frame)
        self.mobile_entry.grid(row=2, column=1, padx=5, pady=5)

        self.add_student_btn = ttk.Button(self.student_frame, text="Add Student", command=self.add_student)
        self.add_student_btn.grid(row=3, column=0, columnspan=2, pady=10)

        # ----- Tab 2: Add Book -----
        self.book_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.book_frame, text="Add Book")

        ttk.Label(self.book_frame, text="Book Code:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.book_code_entry = ttk.Entry(self.book_frame)
        self.book_code_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(self.book_frame, text="Book Title:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.book_title_entry = ttk.Entry(self.book_frame)
        self.book_title_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(self.book_frame, text="Status:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.status_combobox = ttk.Combobox(self.book_frame, values=["Borrowed", "Returned"], state="readonly")
        self.status_combobox.grid(row=2, column=1, padx=5, pady=5)
        self.status_combobox.current(0)

        ttk.Label(self.book_frame, text="Date (YYYY-MM-DD):").grid(row=3, column=0, padx=5, pady=5, sticky="w")
        self.date_entry = ttk.Entry(self.book_frame)
        self.date_entry.grid(row=3, column=1, padx=5, pady=5)

        ttk.Label(self.book_frame, text="Time (HH:MM):").grid(row=4, column=0, padx=5, pady=5, sticky="w")
        self.time_entry = ttk.Entry(self.book_frame)
        self.time_entry.grid(row=4, column=1, padx=5, pady=5)

        self.add_book_btn = ttk.Button(self.book_frame, text="Add Book", command=self.add_book)
        self.add_book_btn.grid(row=5, column=0, columnspan=2, pady=10)

        # ----- Tab 3: Book List -----
        self.book_list_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.book_list_frame, text="Book List")

        self.tree = ttk.Treeview(
            self.book_list_frame,
            columns=("Book Code", "Title", "Status", "Date", "Time"),
            show="headings"
        )
        self.tree.heading("Book Code", text="Book Code")
        self.tree.heading("Title", text="Title")
        self.tree.heading("Status", text="Status")
        self.tree.heading("Date", text="Date")
        self.tree.heading("Time", text="Time")
        self.tree.pack(expand=True, fill="both")

        btn_frame_book = ttk.Frame(self.book_list_frame)
        btn_frame_book.pack(pady=5)
        self.refresh_book_btn = ttk.Button(btn_frame_book, text="Refresh List", command=self.refresh_book_list)
        self.refresh_book_btn.pack(side=tk.LEFT, padx=5)
        self.edit_book_btn = ttk.Button(btn_frame_book, text="Edit Book", command=self.edit_book)
        self.edit_book_btn.pack(side=tk.LEFT, padx=5)
        self.delete_book_btn = ttk.Button(btn_frame_book, text="Delete Book", command=self.delete_book)
        self.delete_book_btn.pack(side=tk.LEFT, padx=5)

        # ----- Tab 4: Student List -----
        self.student_list_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.student_list_frame, text="Student List")

        self.student_tree = ttk.Treeview(
            self.student_list_frame,
            columns=("Student ID", "First Name", "Last Name", "Mobile"),
            show="headings"
        )
        self.student_tree.heading("Student ID", text="Student ID")
        self.student_tree.heading("First Name", text="First Name")
        self.student_tree.heading("Last Name", text="Last Name")
        self.student_tree.heading("Mobile", text="Mobile")
        self.student_tree.pack(expand=True, fill="both")

        btn_frame_student = ttk.Frame(self.student_list_frame)
        btn_frame_student.pack(pady=5)
        self.refresh_student_btn = ttk.Button(btn_frame_student, text="Refresh Student List", command=self.refresh_student_list)
        self.refresh_student_btn.pack(side=tk.LEFT, padx=5)
        self.edit_student_btn = ttk.Button(btn_frame_student, text="Edit Student", command=self.edit_student)
        self.edit_student_btn.pack(side=tk.LEFT, padx=5)
        self.delete_student_btn = ttk.Button(btn_frame_student, text="Delete Student", command=self.delete_student)
        self.delete_student_btn.pack(side=tk.LEFT, padx=5)

        # Refresh the book and student lists at startup
        self.refresh_book_list()
        self.refresh_student_list()

    # -----------------------------
    # Student and Book Add Functions
    # -----------------------------
    def add_student(self):
        first_name = self.first_name_entry.get().strip()
        last_name = self.last_name_entry.get().strip()
        mobile = self.mobile_entry.get().strip()

        if not first_name or not last_name or not mobile:
            messagebox.showerror("Error", "All fields are required for student.")
            return

        # Generate a new student ID (auto-increment)
        current_students = load_data(STUDENTS_FILE)
        if current_students:
            try:
                new_id = max(int(student["student_id"]) for student in current_students) + 1
            except Exception:
                new_id = 1
        else:
            new_id = 1

        new_student = Student(student_id=str(new_id), first_name=first_name, last_name=last_name, mobile=mobile)
        add_student(new_student)
        messagebox.showinfo("Success", "Student added successfully.")

        # Clear the entry fields
        self.first_name_entry.delete(0, tk.END)
        self.last_name_entry.delete(0, tk.END)
        self.mobile_entry.delete(0, tk.END)
        self.refresh_student_list()

    def add_book(self):
        book_code = self.book_code_entry.get().strip()
        book_title = self.book_title_entry.get().strip()
        status = self.status_combobox.get().strip()
        date = self.date_entry.get().strip()
        time_val = self.time_entry.get().strip()

        if not book_code or not book_title or not status or not date or not time_val:
            messagebox.showerror("Error", "All fields are required for book.")
            return

        new_book = Book(book_id=book_code, title=book_title, status=status, date=date, time=time_val)
        add_book(new_book)
        messagebox.showinfo("Success", "Book added successfully.")

        # Clear the entry fields
        self.book_code_entry.delete(0, tk.END)
        self.book_title_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)
        self.time_entry.delete(0, tk.END)
        self.status_combobox.current(0)
        self.refresh_book_list()

    # -----------------------------
    # Refresh List Functions
    # -----------------------------
    def refresh_book_list(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        current_books = load_data(BOOKS_FILE)
        for book in current_books:
            self.tree.insert("", tk.END, values=(
                book["book_id"],
                book["title"],
                book["status"],
                book["date"],
                book["time"]
            ))

    def refresh_student_list(self):
        for item in self.student_tree.get_children():
            self.student_tree.delete(item)
        current_students = load_data(STUDENTS_FILE)
        for student in current_students:
            self.student_tree.insert("", tk.END, values=(
                student["student_id"],
                student["first_name"],
                student["last_name"],
                student["mobile"],
            ))

    # -----------------------------
    # Delete and Edit Functions for Books
    # -----------------------------
    def delete_book(self):
        selected_item = self.tree.focus()
        if not selected_item:
            messagebox.showerror("Error", "No book selected.")
            return

        book_data = self.tree.item(selected_item, 'values')
        if not book_data:
            return

        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete the selected book?")
        if confirm:
            current_books = load_data(BOOKS_FILE)
            new_books = [b for b in current_books if b["book_id"] != book_data[0]]
            save_data(BOOKS_FILE, new_books)
            messagebox.showinfo("Success", "Book deleted successfully.")
            self.refresh_book_list()

    def edit_book(self):
        selected_item = self.tree.focus()
        if not selected_item:
            messagebox.showerror("Error", "No book selected.")
            return

        book_data = self.tree.item(selected_item, 'values')
        if not book_data:
            return

        edit_window = tk.Toplevel(self)
        edit_window.title("Edit Book")

        ttk.Label(edit_window, text="Book Code:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        book_code_entry = ttk.Entry(edit_window)
        book_code_entry.grid(row=0, column=1, padx=5, pady=5)
        book_code_entry.insert(0, book_data[0])

        ttk.Label(edit_window, text="Book Title:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        book_title_entry = ttk.Entry(edit_window)
        book_title_entry.grid(row=1, column=1, padx=5, pady=5)
        book_title_entry.insert(0, book_data[1])

        ttk.Label(edit_window, text="Status:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        status_combobox = ttk.Combobox(edit_window, values=["Borrowed", "Returned"], state="readonly")
        status_combobox.grid(row=2, column=1, padx=5, pady=5)
        status_combobox.set(book_data[2])

        ttk.Label(edit_window, text="Date (YYYY-MM-DD):").grid(row=3, column=0, padx=5, pady=5, sticky="w")
        date_entry = ttk.Entry(edit_window)
        date_entry.grid(row=3, column=1, padx=5, pady=5)
        date_entry.insert(0, book_data[3])

        ttk.Label(edit_window, text="Time (HH:MM):").grid(row=4, column=0, padx=5, pady=5, sticky="w")
        time_entry = ttk.Entry(edit_window)
        time_entry.grid(row=4, column=1, padx=5, pady=5)
        time_entry.insert(0, book_data[4])

        def save_book_changes():
            updated_code = book_code_entry.get().strip()
            updated_title = book_title_entry.get().strip()
            updated_status = status_combobox.get().strip()
            updated_date = date_entry.get().strip()
            updated_time = time_entry.get().strip()

            if not (updated_code and updated_title and updated_status and updated_date and updated_time):
                messagebox.showerror("Error", "All fields are required.")
                return

            all_books = load_data(BOOKS_FILE)
            for book in all_books:
                if book["book_id"] == book_data[0]:
                    book["book_id"] = updated_code
                    book["title"] = updated_title
                    book["status"] = updated_status
                    book["date"] = updated_date
                    book["time"] = updated_time
                    break
            save_data(BOOKS_FILE, all_books)
            messagebox.showinfo("Success", "Book updated successfully.")
            edit_window.destroy()
            self.refresh_book_list()

        ttk.Button(edit_window, text="Save", command=save_book_changes).grid(row=5, column=0, columnspan=2, pady=10)

    # -----------------------------
    # Delete and Edit Functions for Students
    # -----------------------------
    def delete_student(self):
        selected_item = self.student_tree.focus()
        if not selected_item:
            messagebox.showerror("Error", "No student selected.")
            return

        student_data = self.student_tree.item(selected_item, 'values')
        if not student_data:
            return

        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete the selected student?")
        if confirm:
            current_students = load_data(STUDENTS_FILE)
            new_students = [s for s in current_students if s["student_id"] != student_data[0]]
            save_data(STUDENTS_FILE, new_students)
            messagebox.showinfo("Success", "Student deleted successfully.")
            self.refresh_student_list()

    def edit_student(self):
        selected_item = self.student_tree.focus()
        if not selected_item:
            messagebox.showerror("Error", "No student selected.")
            return

        student_data = self.student_tree.item(selected_item, 'values')
        if not student_data:
            return

        edit_window = tk.Toplevel(self)
        edit_window.title("Edit Student")

        ttk.Label(edit_window, text="First Name:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        first_name_entry = ttk.Entry(edit_window)
        first_name_entry.grid(row=0, column=1, padx=5, pady=5)
        first_name_entry.insert(0, student_data[1])

        ttk.Label(edit_window, text="Last Name:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        last_name_entry = ttk.Entry(edit_window)
        last_name_entry.grid(row=1, column=1, padx=5, pady=5)
        last_name_entry.insert(0, student_data[2])

        ttk.Label(edit_window, text="Mobile Number:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        mobile_entry = ttk.Entry(edit_window)
        mobile_entry.grid(row=2, column=1, padx=5, pady=5)
        mobile_entry.insert(0, student_data[3])

        def save_student_changes():
            updated_first = first_name_entry.get().strip()
            updated_last = last_name_entry.get().strip()
            updated_mobile = mobile_entry.get().strip()

            if not (updated_first and updated_last and updated_mobile):
                messagebox.showerror("Error", "All fields are required.")
                return

            all_students = load_data(STUDENTS_FILE)
            for student in all_students:
                if student["student_id"] == student_data[0]:
                    student["first_name"] = updated_first
                    student["last_name"] = updated_last
                    student["mobile"] = updated_mobile
                    break
            save_data(STUDENTS_FILE, all_students)
            messagebox.showinfo("Success", "Student updated successfully.")
            edit_window.destroy()
            self.refresh_student_list()

        ttk.Button(edit_window, text="Save", command=save_student_changes).grid(row=3, column=0, columnspan=2, pady=10)

if __name__ == "__main__":
    app = LibraryApp()
    app.mainloop()
