import tkinter as tk
from tkinter import ttk, messagebox
from database.db_manager import DatabaseManager
from ui.cashier_interface import CashierInterface
from ui.owner_interface import OwnerInterface

class LoginInterface:
    def __init__(self, root):
        self.root = root
        self.db_manager = DatabaseManager()
        self.db_manager.insert_sample_data()
        self.setup_ui()

    def setup_ui(self):
        self.root.minsize(800, 600)

        # Light purple background
        main_frame = tk.Frame(self.root, bg='#f3e6f9', padx=50, pady=50)
        main_frame.pack(fill=tk.BOTH, expand=True)

        title_label = tk.Label(main_frame, text="ScoopMaster POS",
                              font=('Segoe UI', 32, 'bold'),
                              fg='#4a235a', bg='#f3e6f9')
        title_label.pack(pady=(0, 20))

        subtitle_label = tk.Label(main_frame, text="Frosty Bites Ice Cream Shop",
                                 font=('Segoe UI', 18),
                                 fg='#7d3c98', bg='#f3e6f9')
        subtitle_label.pack(pady=(0, 50))

        login_frame = tk.Frame(main_frame, bg='#ffffff', relief=tk.RAISED, borderwidth=2)
        login_frame.pack(pady=20, padx=100, fill=tk.BOTH, expand=True)

        login_title = tk.Label(login_frame, text="Select Cashier & Enter PIN",
                              font=('Segoe UI', 20, 'bold'),
                              fg='#4a235a', bg='#ffffff')
        login_title.pack(pady=(30, 20))

        cashier_frame = tk.Frame(login_frame, bg='#ffffff')
        cashier_frame.pack(pady=15)

        tk.Label(cashier_frame, text="Cashier:", font=('Segoe UI', 14, 'bold'),
                bg='#ffffff', fg='#6c3483').pack(side=tk.LEFT, padx=(0, 15))

        self.cashier_var = tk.StringVar()
        cashiers = self.db_manager.get_cashiers()
        cashier_names = [cashier[1] for cashier in cashiers]

        cashier_combo = ttk.Combobox(cashier_frame, textvariable=self.cashier_var,
                                    values=cashier_names, state="readonly",
                                    font=('Segoe UI', 12), width=25)
        cashier_combo.pack(side=tk.LEFT)

        pin_frame = tk.Frame(login_frame, bg='#ffffff')
        pin_frame.pack(pady=20)

        tk.Label(pin_frame, text="PIN:", font=('Segoe UI', 14, 'bold'),
                bg='#ffffff', fg='#6c3483').pack(side=tk.LEFT, padx=(0, 15))

        self.pin_var = tk.StringVar()
        pin_entry = tk.Entry(pin_frame, textvariable=self.pin_var,
                           show="*", font=('Segoe UI', 14), width=20,
                           relief=tk.SUNKEN, borderwidth=2)
        pin_entry.pack(side=tk.LEFT, padx=(20, 0))

        button_frame = tk.Frame(login_frame, bg='#ffffff')
        button_frame.pack(pady=40)

        login_btn = tk.Button(button_frame, text="Login as Cashier",
                             font=('Segoe UI', 14, 'bold'),
                             bg='#a569bd', fg='white',
                             width=18, height=3,
                             relief=tk.RAISED, borderwidth=3,
                             cursor='hand2',
                             command=self.cashier_login)
        login_btn.pack(side=tk.LEFT, padx=15)

        owner_btn = tk.Button(button_frame, text="Owner Login",
                             font=('Segoe UI', 14, 'bold'),
                             bg='#884ea0', fg='white',
                             width=15, height=3,
                             relief=tk.RAISED, borderwidth=3,
                             cursor='hand2',
                             command=self.owner_login)
        owner_btn.pack(side=tk.LEFT, padx=15)

        # Pressing Enter triggers cashier login
        pin_entry.bind('<Return>', lambda event: self.cashier_login())

    def cashier_login(self):
        name = self.cashier_var.get()
        pin = self.pin_var.get()

        if not name or not pin:
            messagebox.showwarning("Login Error", "Please select a cashier and enter PIN")
            return

        cashier_id = self.db_manager.authenticate_cashier(name, pin)
        if cashier_id:
            self.open_cashier_interface(cashier_id, name)
        else:
            messagebox.showerror("Login Failed", "Invalid cashier name or PIN")
            self.pin_var.set("")

    def owner_login(self):
        name = "Manager"
        pin = self.pin_var.get()

        if not pin:
            messagebox.showwarning("Login Error", "Please enter Owner PIN")
            return

        if pin == "0000":
            self.open_owner_interface()
        else:
            messagebox.showerror("Login Failed", "Invalid Owner PIN")
            self.pin_var.set("")

    def open_cashier_interface(self, cashier_id, cashier_name):
        for widget in self.root.winfo_children():
            widget.destroy()
        CashierInterface(self.root, cashier_id, cashier_name, self.db_manager)

    def open_owner_interface(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        OwnerInterface(self.root, self.db_manager)
