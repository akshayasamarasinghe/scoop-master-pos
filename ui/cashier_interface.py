import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
from datetime import datetime

from components.rounded_button import RoundedButton
from models.beverage import Beverage, Flavor
from models.decorators import *

class CashierInterface:
    def __init__(self, root, cashier_id, cashier_name, db_manager):
        self.root = root
        self.cashier_id = cashier_id
        self.cashier_name = cashier_name
        self.db_manager = db_manager
        self.cart = []
        self.current_item = None
        self.images = {}
        self.setup_ui()

    def setup_ui(self):
        self.root.title("ScoopMaster POS")
        self.root.geometry("1200x800")
        self.root.configure(bg="#f5f0ff")

        self.title_font = ('Segoe UI', 20, 'bold')
        self.header_font = ('Segoe UI', 16, 'bold')
        self.label_font = ('Segoe UI', 12, 'bold')
        self.text_font = ('Segoe UI', 11)
        self.button_font = ('Segoe UI', 12, 'bold')
        self.price_font = ('Segoe UI', 14, 'bold')

        # Header
        header_frame = tk.Frame(self.root, bg="#ffffff", height=100)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)

        logout_btn = RoundedButton(header_frame,
                                   text="Logout",
                                   bg="#e74c3c",
                                   fg="white",
                                   font=self.button_font,
                                   command=self.logout)
        logout_btn.pack(side=tk.RIGHT, padx=10, pady=20)

        tk.Label(header_frame, text=f"Cashier: {self.cashier_name}",
                 font=self.text_font, fg="#000000", bg='#ffffff').pack(side=tk.RIGHT, padx=20)

        tk.Label(header_frame, text="🍨 ScoopMaster POS 🍨",
                 font=self.title_font, fg="#6c5ce7", bg='#ffffff').pack(side=tk.LEFT, padx=20, pady=20)

        # Main container
        main_container = tk.Frame(self.root, bg='#f5f0ff')
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        main_container.grid_columnconfigure(0, weight=2)
        main_container.grid_columnconfigure(1, weight=2)
        main_container.grid_columnconfigure(2, weight=1)
        main_container.grid_rowconfigure(0, weight=1)

        # Panels
        left_panel = tk.Frame(main_container, bg='#f5f0ff')
        left_panel.grid(row=0, column=0, sticky='nsew', padx=(0, 10))

        center_panel = tk.Frame(main_container, bg='#ffffff')
        center_panel.grid(row=0, column=1, sticky='nsew', padx=(0, 10))

        right_panel = tk.Frame(main_container, bg='#fdfdfd')
        right_panel.grid(row=0, column=2, sticky='nsew')

        self.create_item_builder(left_panel)
        self.create_cart_list(center_panel)
        self.create_total_section(right_panel)

    def create_item_builder(self, parent):
        canvas = tk.Canvas(parent, bg='#f5f0ff', highlightthickness=0)
        v_scroll = tk.Scrollbar(parent, orient="vertical", command=canvas.yview, width=20)
        h_scroll = tk.Scrollbar(parent, orient="horizontal", command=canvas.xview)

        scrollable_frame = tk.Frame(canvas, bg='#f5f0ff')
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)

        canvas.pack(side="left", fill="both", expand=True)
        v_scroll.pack(side="right", fill="y")
        h_scroll.pack(side="bottom", fill="x")

        builder_frame = tk.LabelFrame(scrollable_frame, text="Build Your Ice Cream",
                                      font=self.header_font, bg='#f5f0ff', fg='#6c5ce7',
                                      padx=10, pady=10)
        builder_frame.pack(fill=tk.BOTH, expand=True, pady=5, padx=5)

        self.create_flavor_section(builder_frame)
        self.create_scoop_section(builder_frame)
        self.create_toppings_section(builder_frame)
        self.create_mixins_section(builder_frame)

        bottom_frame = tk.Frame(scrollable_frame, bg='#f5f0ff')
        bottom_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=5, pady=5)
        self.create_item_controls(bottom_frame)

        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

    def create_flavor_section(self, parent):
        flavor_frame = tk.LabelFrame(parent, text="Select Ice Cream Flavor",
                                     font=self.label_font, bg='#f5f0ff', fg='#6c5ce7')
        flavor_frame.pack(fill=tk.X, pady=5)

        flavors = ["Vanilla", "Chocolate", "Strawberry", "Mango"]
        self.flavor_var = tk.StringVar()
        button_frame = tk.Frame(flavor_frame, bg='#f5f0ff')
        button_frame.pack(pady=10)

        for i, flavor in enumerate(flavors):
            self.images[flavor] = self.load_image(flavor.lower(), (80, 80))
            btn = tk.Radiobutton(button_frame, text=flavor,
                                 variable=self.flavor_var, value=flavor,
                                 image=self.images[flavor], compound="top",
                                 indicatoron=False, width=100, height=100,
                                 font=self.button_font, bg="#ffffff",
                                 selectcolor="#a29bfe",
                                 command=self.update_current_item)
            btn.grid(row=i//2, column=i%2, padx=10, pady=10)

    def create_scoop_section(self, parent):
        scoop_frame = tk.LabelFrame(parent, text="Select Number of Scoops",
                                    font=self.label_font, bg='#f5f0ff', fg='#6c5ce7')
        scoop_frame.pack(fill=tk.X, pady=5)

        self.scoop_var = tk.IntVar(value=1)
        for i in range(1, 6):
            rb = tk.Radiobutton(scoop_frame, text=f"{i} Scoop(s)", variable=self.scoop_var, value=i,
                                font=self.button_font, bg="#ffffff",
                                selectcolor="#a29bfe",
                                command=self.update_current_item)
            rb.pack(side=tk.LEFT, padx=5, pady=5)

    def create_toppings_section(self, parent):
        topping_frame = tk.LabelFrame(parent, text="Select Toppings",
                                      font=self.label_font, bg='#f5f0ff', fg='#6c5ce7')
        topping_frame.pack(fill=tk.X, pady=5)

        self.topping_vars = {}
        toppings = ["Nuts", "Chocolate Chips", "Cherry"]
        for i, name in enumerate(toppings):
            var = tk.IntVar()
            self.topping_vars[name] = var
            self.images[name] = self.load_image(name.replace(" ", "_").lower(), (50, 50))
            cb = tk.Checkbutton(topping_frame, text=name,
                                variable=var, image=self.images[name], compound="top",
                                bg="#ffffff", font=self.button_font,
                                selectcolor="#a29bfe",
                                command=self.update_current_item)
            cb.grid(row=0, column=i, padx=10, pady=5)

    def create_mixins_section(self, parent):
        mixin_frame = tk.LabelFrame(parent, text="Select Mix-ins",
                                    font=self.label_font, bg='#f5f0ff', fg='#6c5ce7')
        mixin_frame.pack(fill=tk.X, pady=5)

        self.mixin_vars = {}
        mixins = ["Caramel", "Oreo"]
        for i, name in enumerate(mixins):
            var = tk.IntVar()
            self.mixin_vars[name] = var
            self.images[name] = self.load_image(name.lower(), (50, 50))
            cb = tk.Checkbutton(mixin_frame, text=name,
                                variable=var, image=self.images[name], compound="top",
                                bg="#ffffff", font=self.button_font,
                                selectcolor="#a29bfe",
                                command=self.update_current_item)
            cb.grid(row=0, column=i, padx=10, pady=5)

    def create_item_controls(self, parent):
        add_btn = tk.Button(parent, text="Add to Cart", font=self.button_font,
                            bg="#6c5ce7", fg="white", command=self.add_to_cart)
        add_btn.pack(side=tk.LEFT, padx=5, pady=5)
        clear_btn = tk.Button(parent, text="Clear Selection", font=self.button_font,
                              bg="#a29bfe", fg="white", command=self.clear_current_item)
        clear_btn.pack(side=tk.LEFT, padx=5, pady=5)

    def create_cart_list(self, parent):
        self.cart_listbox = tk.Listbox(parent, font=self.text_font)
        self.cart_listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    def create_total_section(self, parent):
        self.total_label = tk.Label(parent, text="Total: LKR 0",
                                    font=self.price_font, bg='#fdfdfd')
        self.total_label.pack(padx=5, pady=5)

        # Proceed Button (shade 1)
        proceed_btn = tk.Button(parent, text="Proceed", font=self.button_font,
                                bg="#6c5ce7", fg="white", command=self.proceed_to_bill)
        proceed_btn.pack(padx=5, pady=10)

        # Remove Selected Item (shade 2)
        remove_btn = tk.Button(parent, text="Remove Selected Item", font=self.button_font,
                               bg="#9b59b6", fg="white", command=self.remove_selected_item)
        remove_btn.pack(padx=5, pady=5)

        # Clear All Items (shade 3)
        clear_all_btn = tk.Button(parent, text="Clear All Items", font=self.button_font,
                                  bg="#8e44ad", fg="white", command=self.clear_all_items)
        clear_all_btn.pack(padx=5, pady=5)

    def update_current_item(self):
        flavor = self.flavor_var.get()
        scoops = self.scoop_var.get()
        toppings = [name for name, var in self.topping_vars.items() if var.get() == 1]
        mixins = [name for name, var in self.mixin_vars.items() if var.get() == 1]
        self.current_item = {"flavor": flavor, "scoops": scoops,
                             "toppings": toppings, "mixins": mixins}

    def add_to_cart(self):
        if not self.current_item or not self.current_item.get("flavor"):
            messagebox.showwarning("Warning", "Please select a flavor.")
            return
        self.cart.append(self.current_item.copy())
        self.update_cart_display()
        self.clear_current_item()

    def clear_current_item(self):
        self.flavor_var.set(None)
        self.scoop_var.set(1)
        for var in self.topping_vars.values():
            var.set(0)
        for var in self.mixin_vars.values():
            var.set(0)
        self.current_item = None

    def update_cart_display(self):
        self.cart_listbox.delete(0, tk.END)
        total = 0
        for idx, item in enumerate(self.cart, 1):
            desc = f"{idx}. {item['flavor']}, {item['scoops']} scoop(s)"
            if item['toppings']:
                desc += f", Toppings: {', '.join(item['toppings'])}"
            if item['mixins']:
                desc += f", Mix-ins: {', '.join(item['mixins'])}"
            price = 350*item['scoops'] + 50*len(item['toppings']) + 60*len(item['mixins'])
            total += price
            self.cart_listbox.insert(tk.END, f"{desc} - LKR {price}")
        self.total_label.config(text=f"Total: LKR {total}")

    def remove_selected_item(self):
        selected = self.cart_listbox.curselection()
        if not selected:
            messagebox.showwarning("Item Clear", "Please select an item to remove.")
            return
        for index in reversed(selected):
            del self.cart[index]
        self.update_cart_display()

    def clear_all_items(self):
        if messagebox.askyesno("Clear All", "Are you sure you want to remove all items from cart?"):
            self.cart.clear()
            self.update_cart_display()

    def proceed_to_bill(self):
        if not self.cart:
            messagebox.showwarning("Warning", "Cart is empty. Please add items.")
            return

        bill_text = "--------- ScoopMaster Bill ---------\n"
        bill_text += f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        bill_text += f"Cashier: {self.cashier_name}\n\n"

        total = 0
        for idx, item in enumerate(self.cart, 1):
            desc = f"{idx}. {item['flavor']} ({item['scoops']} scoop(s))"
            if item['toppings']:
                desc += f" | Toppings: {', '.join(item['toppings'])}"
            if item['mixins']:
                desc += f" | Mix-ins: {', '.join(item['mixins'])}"
            price = 350*item['scoops'] + 50*len(item['toppings']) + 60*len(item['mixins'])
            total += price
            bill_text += f"{desc} - LKR {price}\n"

        bill_text += f"\nTotal: LKR {total}\n"
        bill_text += "\nThank You for your visit!\n"
        bill_text += "\nCompany: 123 Frostry Bites, Galle Road, Colombo 05\n"
        bill_text += "Phone: 01125859754 | Other outlets: Kandy, Negombo\n"
        bill_text += "-----------------------------------\n"

        bill_window = tk.Toplevel(self.root)
        bill_window.title("Customer Bill")
        bill_window.geometry("450x600")
        bill_window.configure(bg="white")

        text_widget = tk.Text(bill_window, wrap=tk.WORD, font=self.text_font, bg="white")
        text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        text_widget.insert(tk.END, bill_text)
        text_widget.config(state=tk.DISABLED)

        print_btn = tk.Button(bill_window, text="Print Bill", font=self.button_font,
                              bg="#6c5ce7", fg="white",
                              command=lambda: self.print_bill(bill_window))
        print_btn.pack(pady=10)

    def print_bill(self, bill_window):
        messagebox.showinfo("Print", "Bill sent to printer!")
        bill_window.destroy()
        self.cart.clear()
        self.update_cart_display()

    def logout(self):
        from ui.login_interface import LoginInterface
        if messagebox.askyesno("Logout", "Are you sure you want to logout?\nAny items in cart will be lost."):
            for widget in self.root.winfo_children():
                widget.destroy()
            LoginInterface(self.root)

    def load_image(self, name, size):
        """Load image from assets folder, supports .jpg or .png"""
        for ext in [".jpg", ".png"]:
            path = f"assets/{name}{ext}"
            if os.path.exists(path):
                img = Image.open(path).resize(size)
                return ImageTk.PhotoImage(img)
        return None

if __name__ == "__main__":
    import sys
    sys.path.append("..")
    class DummyDBManager: pass
    db_manager = DummyDBManager()
    root = tk.Tk()
    app = CashierInterface(root, cashier_id=1, cashier_name="Test Cashier", db_manager=db_manager)
    root.mainloop()
