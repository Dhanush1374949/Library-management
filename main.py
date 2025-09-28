import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
db = Database("library.db")

class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System ")
        self.root.geometry("1920x1080")
        self.root.config(bg="lightgray")

        self.name_var = tk.StringVar()
        self.desc_var = tk.StringVar()
        self.title_var = tk.StringVar()
        self.author_var = tk.StringVar()
        self.year_var = tk.StringVar()
        self.isbn_var = tk.StringVar()

        input_frame = tk.Frame(root, padx=10, pady=10, bg="lightgray")
        input_frame.pack(padx=10, pady=10)

        button_frame = tk.Frame(root, bg="lightgray")
        button_frame.pack( padx=10, pady=5)

        table_frame = tk.Frame(root)
        table_frame.pack(fill="both", expand=True, padx=10, pady=10)

        tk.Label(input_frame, text="Order:", bg="lightgray").grid(row=0, column=0, sticky="w")
        tk.Entry(input_frame, textvariable=self.name_var).grid(row=0, column=1, padx=5, pady=5)

        tk.Label(input_frame, text="Description:", bg="lightgray").grid(row=0, column=2, sticky="w")
        tk.Entry(input_frame, textvariable=self.desc_var).grid(row=0, column=3, padx=5, pady=5)

        tk.Label(input_frame, text="Title:", bg="lightgray").grid(row=1, column=0, sticky="w")
        tk.Entry(input_frame, textvariable=self.title_var).grid(row=1, column=1, padx=5, pady=5)

        tk.Label(input_frame, text="Author:", bg="lightgray").grid(row=1, column=2, sticky="w")
        tk.Entry(input_frame, textvariable=self.author_var).grid(row=1, column=3, padx=5, pady=5)

        tk.Label(input_frame, text="Year:", bg="lightgray").grid(row=2, column=0, sticky="w")
        tk.Entry(input_frame, textvariable=self.year_var).grid(row=2, column=1, padx=5, pady=5)

        tk.Label(input_frame, text="ISBN:", bg="lightgray").grid(row=2, column=2, sticky="w")
        tk.Entry(input_frame, textvariable=self.isbn_var).grid(row=2, column=3, padx=5, pady=5)


        tk.Button(button_frame, text="Add Book", command=self.add_book, bg="blue", fg="white", width=12).pack(side="left", padx=5)
        tk.Button(button_frame, text="Update", command=self.update_book, bg="green", fg="white", width=12).pack(side="left", padx=5)
        tk.Button(button_frame, text="Delete", command=self.delete_book, bg="red", fg="white", width=12).pack(side="left", padx=5)
        tk.Button(button_frame, text="Clear", command=self.clear_fields, bg="black", fg="white", width=12).pack(side="left", padx=5)

        # Table
        self.tree = ttk.Treeview(table_frame, columns=("ID", "Name", "Description", "Title", "Author", "Year", "ISBN"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Order")
        self.tree.heading("Description", text="Description")
        self.tree.heading("Title", text="Title")
        self.tree.heading("Author", text="Author")
        self.tree.heading("Year", text="Year")
        self.tree.heading("ISBN", text="ISBN")

        self.tree.column("ID", width=40)
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<ButtonRelease-1>", self.select_row)
        self.load_books()

    def load_books(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for row in db.fetch():
            self.tree.insert("", "end", values=row)

    def add_book(self):
        if self.name_var.get() == "" or self.title_var.get() == "":
            messagebox.showwarning("Input Error", "Name and Title are required!")
            return
        db.insert(self.name_var.get(), self.desc_var.get(), self.title_var.get(),
                  self.author_var.get(), self.year_var.get(), self.isbn_var.get())
        self.load_books()
        self.clear_fields()

    def select_row(self, event):
        selected = self.tree.focus()
        if selected:
            data = self.tree.item(selected)["values"]
            self.clear_fields()
            self.name_var.set(data[1])
            self.desc_var.set(data[2])
            self.title_var.set(data[3])
            self.author_var.set(data[4])
            self.year_var.set(data[5])
            self.isbn_var.set(data[6])
            self.selected_id = data[0]

    def update_book(self):
        try:
            db.update(self.selected_id, self.name_var.get(), self.desc_var.get(), self.title_var.get(),
                      self.author_var.get(), self.year_var.get(), self.isbn_var.get())
            self.load_books()
            self.clear_fields()
        except AttributeError:
            messagebox.showerror("Update Error", "Select a book to update.")

    def delete_book(self):
        try:
            db.remove(self.selected_id)
            self.load_books()
            self.clear_fields()
        except AttributeError:
            messagebox.showerror("Delete Error", "Select a book to delete.")

    def clear_fields(self):
        self.name_var.set("")
        self.desc_var.set("")
        self.title_var.set("")
        self.author_var.set("")
        self.year_var.set("")
        self.isbn_var.set("")

# to run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()
