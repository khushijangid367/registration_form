import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import sqlite3
import re

# Function to validate email
def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# Function to create database and table
def create_db():
    conn = sqlite3.connect('registration.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    phone TEXT,
                    address TEXT
                )''')
    conn.commit()
    conn.close()

# Function to insert data into database
def insert_data(name, email, password, phone, address):
    try:
        conn = sqlite3.connect('registration.db')
        c = conn.cursor()
        c.execute("INSERT INTO users (name, email, password, phone, address) VALUES (?, ?, ?, ?, ?)",
                  (name, email, password, phone, address))
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False

# Function to handle form submission
def submit_form():
    name = name_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    confirm_password = confirm_password_entry.get()
    phone = phone_entry.get()
    address = address_entry.get()

    if not name or not email or not password or not confirm_password:
        messagebox.showerror("Error", "Please fill in all required fields.")
        return

    if password != confirm_password:
        messagebox.showerror("Error", "Passwords do not match.")
        return

    if not is_valid_email(email):
        messagebox.showerror("Error", "Invalid email address.")
        return

    if insert_data(name, email, password, phone, address):
        messagebox.showinfo("Success", "Registration successful!")
        # Clear the form
        name_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)
        confirm_password_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        address_entry.delete(0, tk.END)
    else:
        messagebox.showerror("Error", "Email already exists.")

# Create database
create_db()

# Create the main window
root = tk.Tk()
root.title("Registration Form")
root.geometry("600x600")
root.configure(bg="#e6f0fb")
root.resizable(True, True)

style = ttk.Style(root)
style.theme_use('default')
style.configure('TLabel', background='#ffffff', font=('Segoe UI', 10), foreground='#333333')
style.configure('TEntry', padding=6)
style.configure('Accent.TButton', font=('Segoe UI', 11, 'bold'), foreground='#ffffff', background='#4a90e2')
style.map('Accent.TButton', background=[('active', '#357abd')])

card = tk.Frame(root, bg='#ffffff', bd=1, relief='solid')
card.place(relx=0.5, rely=0.5, anchor='center', width=500, height=500)

header = tk.Label(card, text='Register Account', bg='#4a90e2', fg='white', font=('Segoe UI', 16, 'bold'), pady=14)
header.pack(fill='x')

content = tk.Frame(card, bg='#ffffff', padx=24, pady=18)
content.pack(fill='both', expand=True)

subtitle = tk.Label(content, text='Enter your details to create a new account.', bg='#ffffff', fg='#555555', font=('Segoe UI', 10))
subtitle.grid(row=0, column=0, columnspan=2, sticky='w', pady=(0, 14))

label_opts = {'sticky': 'w', 'padx': 0, 'pady': 8}
entry_opts = {'padx': 0, 'pady': 8, 'ipady': 4, 'sticky': 'ew'}
content.columnconfigure(1, weight=1)

# Create labels and entries
ttk.Label(content, text='Name:').grid(row=1, column=0, **label_opts)
name_entry = ttk.Entry(content)
name_entry.grid(row=1, column=1, **entry_opts)

ttk.Label(content, text='Email:').grid(row=2, column=0, **label_opts)
email_entry = ttk.Entry(content)
email_entry.grid(row=2, column=1, **entry_opts)

ttk.Label(content, text='Password:').grid(row=3, column=0, **label_opts)
password_entry = ttk.Entry(content, show='*')
password_entry.grid(row=3, column=1, **entry_opts)

ttk.Label(content, text='Confirm Password:').grid(row=4, column=0, **label_opts)
confirm_password_entry = ttk.Entry(content, show='*')
confirm_password_entry.grid(row=4, column=1, **entry_opts)

ttk.Label(content, text='Phone:').grid(row=5, column=0, **label_opts)
phone_entry = ttk.Entry(content)
phone_entry.grid(row=5, column=1, **entry_opts)

ttk.Label(content, text='Address:').grid(row=6, column=0, **label_opts)
address_entry = ttk.Entry(content)
address_entry.grid(row=6, column=1, **entry_opts)

# Submit button
submit_button = ttk.Button(card, text='Register', style='Accent.TButton', command=submit_form)
submit_button.place(relx=0.5, rely=0.95, anchor='center', width=200)

# Run the application
root.mainloop()