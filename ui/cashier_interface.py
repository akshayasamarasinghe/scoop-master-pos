import tkinter as tk
from tkinter import ttk, messagebox
from models.beverage import Beverage, Flavor
from models.decorators import *

class CashierInterface:
    def __init__(self, root, cashier_id, cashier_name, db_manager):
        self.root = root
        self.cashier_id = cashier_id
        self.cashier_name = cashier_name
        self.db_manager = db_manager
        self.cart = []
        self.cart_item_map = {}
        self.current_item = None
        self.selected_flavor = None
        self.selected_scoops = 1
        self.selected_toppings = []
        self.selected_mixins = []
        self.setup_ui()

    def setup_ui(self):
        # Configure root window
        self.root.minsize(1200, 800)

        # Define fonts
        self.title_font = ('Segoe UI', 20, 'bold')
        self.header_font = ('Segoe UI', 16, 'bold')
        self.label_font = ('Segoe UI', 12, 'bold')
        self.text_font = ('Segoe UI', 11)
        self.button_font = ('Segoe UI', 12, 'bold')
        self.price_font = ('Segoe UI', 14, 'bold')

        # Header
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)

        header_left = tk.Frame(header_frame, bg='#2c3e50')
        header_left.pack(side=tk.LEFT, padx=20, pady=10)

        tk.Label(header_left, text="ScoopMaster POS",
                font=self.title_font, fg='white', bg='#2c3e50').pack()
        tk.Label(header_left, text=f"Cashier: {self.cashier_name}",
                font=self.text_font, fg='#bdc3c7', bg='#2c3e50').pack()

        header_right = tk.Frame(header_frame, bg='#2c3e50')
        header_right.pack(side=tk.RIGHT, padx=20, pady=10)

        logout_btn = tk.Button(header_right, text="Logout",
                              font=self.button_font,
                              bg='#e74c3c', fg='white',
                              padx=20, pady=10,
                              command=self.logout)
        logout_btn.pack()

        # Main container with proper grid
        main_container = tk.Frame(self.root, bg='#ecf0f1')
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Configure grid weights for responsive design
        main_container.grid_columnconfigure(0, weight=2)  # Left panel (item builder)
        main_container.grid_columnconfigure(1, weight=1)  # Right panel (cart)
        main_container.grid_rowconfigure(0, weight=1)

        # Left panel - Item builder
        left_panel = tk.Frame(main_container, bg='#ecf0f1')
        left_panel.grid(row=0, column=0, sticky='nsew', padx=(0, 10))

        # Right panel - Shopping cart (bigger now)
        right_panel = tk.Frame(main_container, bg='#ffffff')
        right_panel.grid(row=0, column=1, sticky='nsew')

        self.create_item_builder(left_panel)
        self.create_cart_summary(right_panel)

    def create_item_builder(self, parent):
        # Create a canvas and scrollbar for scrollable content
        canvas = tk.Canvas(parent, bg='#ecf0f1', highlightthickness=0)
        scrollbar = tk.Scrollbar(parent, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#ecf0f1')

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Builder content
        builder_frame = tk.LabelFrame(scrollable_frame, text="Build Ice Cream",
                                     font=self.header_font,
                                     bg='#ecf0f1', fg='#2c3e50',
                                     padx=10, pady=10)
        builder_frame.pack(fill=tk.X, pady=5, padx=5)

        self.create_flavor_section(builder_frame)
        self.create_scoop_section(builder_frame)
        self.create_toppings_section(builder_frame)
        self.create_mixins_section(builder_frame)

        # Fixed bottom section for controls (always visible)
        bottom_frame = tk.Frame(parent, bg='#ecf0f1')
        bottom_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=5, pady=5)

        self.create_item_controls(bottom_frame)

        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Bind mousewheel to canvas
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)

    def create_flavor_section(self, parent):
        flavor_frame = tk.LabelFrame(parent, text="Select Ice Cream Flavor",
                                    font=self.label_font,
                                    bg='#ecf0f1', fg='#2c3e50')
        flavor_frame.pack(fill=tk.X, pady=5)

        flavors = [
            ("Vanilla", "vanilla", "#f9e79f", "LKR 350.00"),
            ("Chocolate", "chocolate", "#d7827e", "LKR 350.00"),
            ("Strawberry", "strawberry", "#f1948a", "LKR 375.00"),
            ("Mango", "mango", "#f8c471", "LKR 400.00")
        ]

        self.flavor_var = tk.StringVar()
        button_frame = tk.Frame(flavor_frame, bg='#ecf0f1')
        button_frame.pack(pady=10)

        for i, (name, value, color, price) in enumerate(flavors):
            btn = tk.Radiobutton(button_frame, text=f"{name}\n{price}",
                               variable=self.flavor_var, value=value,
                               font=self.button_font,
                               bg=color, fg='#2c3e50',
                               width=12, height=2,
                               relief=tk.RAISED, borderwidth=2,
                               command=self.update_current_item)
            btn.grid(row=i//2, column=i%2, padx=8, pady=4, sticky='ew')

        # Make columns expand equally
        button_frame.grid_columnconfigure(0, weight=1)
        button_frame.grid_columnconfigure(1, weight=1)

    def create_scoop_section(self, parent):
        scoop_frame = tk.LabelFrame(parent, text="Select Number of Scoops",
                                   font=self.label_font,
                                   bg='#ecf0f1', fg='#2c3e50')
        scoop_frame.pack(fill=tk.X, pady=5)

        self.scoop_var = tk.IntVar(value=1)
        button_frame = tk.Frame(scoop_frame, bg='#ecf0f1')
        button_frame.pack(pady=8)

        for i in range(1, 6):
            btn = tk.Radiobutton(button_frame, text=f"{i} Scoop{'s' if i > 1 else ''}",
                               variable=self.scoop_var, value=i,
                               font=self.button_font,
                               bg='#a9dfbf', fg='#2c3e50',
                               width=6, height=2,
                               relief=tk.RAISED, borderwidth=2,
                               command=self.update_current_item)
            btn.pack(side=tk.LEFT, padx=4, expand=True, fill=tk.X)

    def create_toppings_section(self, parent):
        topping_frame = tk.LabelFrame(parent, text="Select Toppings (Optional)",
                                     font=self.label_font,
                                     bg='#ecf0f1', fg='#2c3e50')
        topping_frame.pack(fill=tk.X, pady=5)

        toppings = [
            ("Choco Chips", "Choco Chips", "LKR 75.00"),
            ("Sprinkles", "Sprinkles", "LKR 50.00"),
            ("Nuts", "Nuts", "LKR 100.00"),
            ("Fruits", "Fruits", "LKR 125.00")
        ]

        self.topping_vars = {}
        button_frame = tk.Frame(topping_frame, bg='#ecf0f1')
        button_frame.pack(pady=8)

        for i, (display_name, var_name, price) in enumerate(toppings):
            var = tk.BooleanVar()
            self.topping_vars[var_name] = var
            btn = tk.Checkbutton(button_frame, text=f"{display_name}\n{price}",
                               variable=var,
                               font=self.button_font,
                               bg='#fadbd8', fg='#2c3e50',
                               width=10, height=2,
                               relief=tk.RAISED, borderwidth=2,
                               command=self.update_current_item)
            btn.grid(row=i//2, column=i%2, padx=8, pady=4, sticky='ew')

        # Make columns expand equally
        button_frame.grid_columnconfigure(0, weight=1)
        button_frame.grid_columnconfigure(1, weight=1)

    def create_mixins_section(self, parent):
        mixin_frame = tk.LabelFrame(parent, text="Select Mix-ins (Optional)",
                                   font=self.label_font,
                                   bg='#ecf0f1', fg='#2c3e50')
        mixin_frame.pack(fill=tk.X, pady=5)

        mixins = [
            ("Cookies", "Cookies", "LKR 150.00"),
            ("Brownies", "Brownies", "LKR 175.00"),
            ("Fudge", "Fudge", "LKR 125.00")
        ]

        self.mixin_vars = {}
        button_frame = tk.Frame(mixin_frame, bg='#ecf0f1')
        button_frame.pack(pady=8)

        for i, (display_name, var_name, price) in enumerate(mixins):
            var = tk.BooleanVar()
            self.mixin_vars[var_name] = var
            btn = tk.Checkbutton(button_frame, text=f"{display_name}\n{price}",
                               variable=var,
                               font=self.button_font,
                               bg='#d5dbdb', fg='#2c3e50',
                               width=10, height=2,
                               relief=tk.RAISED, borderwidth=2,
                               command=self.update_current_item)
            btn.pack(side=tk.LEFT, padx=8, pady=4, expand=True, fill=tk.X)

    def create_item_controls(self, parent):
        control_frame = tk.LabelFrame(parent, text="Current Item & Actions",
                                     font=self.label_font,
                                     bg='#ecf0f1', fg='#2c3e50',
                                     relief=tk.RAISED, borderwidth=3)
        control_frame.pack(fill=tk.X, pady=5, padx=5)

        self.current_item_label = tk.Label(control_frame, text="Current Item: No item selected",
                                          font=self.text_font,
                                          bg='#ecf0f1', fg='#2c3e50',
                                          wraplength=400)
        self.current_item_label.pack(pady=5)

        self.current_price_label = tk.Label(control_frame, text="Price: LKR 0.00",
                                           font=('Segoe UI', 16, 'bold'),
                                           bg='#ecf0f1', fg='#e74c3c')
        self.current_price_label.pack(pady=5)

        button_frame = tk.Frame(control_frame, bg='#ecf0f1')
        button_frame.pack(pady=10, padx=10, fill=tk.X)

        add_btn = tk.Button(button_frame, text="ADD TO CART",
                           font=('Segoe UI', 16, 'bold'),
                           bg='#27ae60', fg='white',
                           height=2,
                           relief=tk.RAISED,
                           borderwidth=4,
                           cursor='hand2',
                           command=self.add_to_cart)
        add_btn.pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)

        clear_btn = tk.Button(button_frame, text="CLEAR",
                             font=('Segoe UI', 12, 'bold'),
                             bg='#f39c12', fg='white',
                             width=8, height=2,
                             relief=tk.RAISED,
                             borderwidth=3,
                             cursor='hand2',
                             command=self.clear_current_item)
        clear_btn.pack(side=tk.RIGHT, padx=5)

    def create_cart_summary(self, parent):
        cart_frame = tk.LabelFrame(parent, text="Shopping Cart",
                                  font=self.header_font,
                                  bg='#ffffff', fg='#2c3e50',
                                  padx=15, pady=15)
        cart_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        # Cart items area
        list_frame = tk.Frame(cart_frame, bg='#ffffff')
        list_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))

        self.cart_listbox = tk.Listbox(list_frame,
                                      font=self.text_font,
                                      bg='#f8f9fa', fg='#2c3e50',
                                      selectbackground='#3498db',
                                      selectforeground='white',
                                      height=15,
                                      relief=tk.SUNKEN,
                                      borderwidth=2)

        scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL)
        self.cart_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.cart_listbox.yview)

        self.cart_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.cart_listbox.bind('<Double-Button-1>', self.remove_from_cart)

        # Total section with prominent styling
        total_frame = tk.Frame(cart_frame, bg='#2c3e50', relief=tk.RAISED, borderwidth=3)
        total_frame.pack(fill=tk.X, pady=10)

        tk.Label(total_frame, text="TOTAL:",
                font=('Segoe UI', 18, 'bold'),
                bg='#2c3e50', fg='white').pack(side=tk.LEFT, padx=15, pady=10)

        self.total_label = tk.Label(total_frame, text="LKR 0.00",
                                   font=('Segoe UI', 20, 'bold'),
                                   bg='#2c3e50', fg='#f1c40f')
        self.total_label.pack(side=tk.RIGHT, padx=15, pady=10)

        # Action buttons
        button_frame = tk.Frame(cart_frame, bg='#ffffff')
        button_frame.pack(fill=tk.X, pady=15)

        clear_cart_btn = tk.Button(button_frame, text="CLEAR CART",
                                  font=self.button_font,
                                  bg='#e74c3c', fg='white',
                                  height=2,
                                  relief=tk.RAISED, borderwidth=3,
                                  cursor='hand2',
                                  command=self.clear_cart)
        clear_cart_btn.pack(fill=tk.X, pady=5)

        complete_btn = tk.Button(button_frame, text="COMPLETE ORDER",
                               font=('Segoe UI', 14, 'bold'),
                               bg='#27ae60', fg='white',
                               height=3,
                               relief=tk.RAISED, borderwidth=4,
                               cursor='hand2',
                               command=self.complete_order)
        complete_btn.pack(fill=tk.X, pady=10)

        # Instructions
        info_label = tk.Label(cart_frame, text="Double-click any item to remove from cart",
                             font=('Segoe UI', 10, 'italic'),
                             fg='#7f8c8d', bg='#ffffff')
        info_label.pack(pady=10)

        self.update_current_item()

    def update_current_item(self):
        flavor = self.flavor_var.get()
        scoops = self.scoop_var.get()

        if not flavor:
            self.current_item_label.config(text="Current Item: No flavor selected")
            self.current_price_label.config(text="Price: LKR 0.00")
            self.current_item = None
            return

        flavor_mapping = {
            'vanilla': Flavor.VANILLA,
            'chocolate': Flavor.CHOCOLATE,
            'strawberry': Flavor.STRAWBERRY,
            'mango': Flavor.MANGO
        }

        self.current_item = Beverage(flavor_mapping[flavor], scoops)

        selected_toppings = [name for name, var in self.topping_vars.items() if var.get()]
        selected_mixins = [name for name, var in self.mixin_vars.items() if var.get()]

        topping_classes = {
            'Choco Chips': ChocoChips,
            'Sprinkles': Sprinkles,
            'Nuts': Nuts,
            'Fruits': Fruits
        }

        mixin_classes = {
            'Cookies': Cookies,
            'Brownies': Brownies,
            'Fudge': Fudge
        }

        for topping in selected_toppings:
            self.current_item = topping_classes[topping](self.current_item)

        for mixin in selected_mixins:
            self.current_item = mixin_classes[mixin](self.current_item)

        description = self.current_item.get_description()
        if len(description) > 40:
            description = description[:37] + "..."

        self.current_item_label.config(text=f"Current Item: {description}")
        price = self.current_item.cost()
        self.current_price_label.config(text=f"Price: LKR {price:.2f}")

    def add_to_cart(self):
        if not self.current_item:
            messagebox.showwarning("No Item", "Please select a flavor first")
            return

        cart_item = {
            'item': self.current_item,
            'description': self.current_item.get_description(),
            'price': self.current_item.cost()
        }

        self.cart.append(cart_item)
        self.update_cart_display()
        self.clear_current_item()

    def remove_from_cart(self, event):
        selection = self.cart_listbox.curselection()
        if selection and hasattr(self, 'cart_item_map'):
            listbox_index = selection[0]
            if listbox_index in self.cart_item_map:
                cart_index = self.cart_item_map[listbox_index]
                if 0 <= cart_index < len(self.cart):
                    del self.cart[cart_index]
                    self.update_cart_display()

    def clear_current_item(self):
        self.flavor_var.set("")
        self.scoop_var.set(1)
        for var in self.topping_vars.values():
            var.set(False)
        for var in self.mixin_vars.values():
            var.set(False)
        self.update_current_item()

    def clear_cart(self):
        if self.cart:
            if messagebox.askyesno("Clear Cart", "Are you sure you want to clear the cart?"):
                self.cart = []
                self.update_cart_display()

    def update_cart_display(self):
        self.cart_listbox.delete(0, tk.END)
        self.cart_item_map = {}
        total = 0

        if not self.cart:
            self.cart_listbox.insert(tk.END, "Your cart is empty")
            self.cart_listbox.insert(tk.END, "")
            self.cart_listbox.insert(tk.END, "Build an ice cream above and")
            self.cart_listbox.insert(tk.END, "   click 'ADD TO CART'")
        else:
            for cart_index, item in enumerate(self.cart):
                description = item['description']
                price = item['price']
                total += price

                # Insert main item line and map it to cart index
                main_line_index = self.cart_listbox.size()
                self.cart_listbox.insert(tk.END, f"Item {cart_index + 1}: {description}")
                self.cart_item_map[main_line_index] = cart_index

                # Insert price line and map it to cart index
                price_line_index = self.cart_listbox.size()
                self.cart_listbox.insert(tk.END, f"   LKR {price:.2f}")
                self.cart_item_map[price_line_index] = cart_index

                # Add separator if not last item
                if cart_index < len(self.cart) - 1:
                    separator_index = self.cart_listbox.size()
                    self.cart_listbox.insert(tk.END, "─" * 30)
                    self.cart_item_map[separator_index] = cart_index

        self.total_label.config(text=f"LKR {total:.2f}")

    def complete_order(self):
        if not self.cart:
            messagebox.showwarning("Empty Cart", "Please add items to cart first")
            return

        total_amount = sum(item['price'] for item in self.cart)

        try:
            order_id = self.db_manager.create_order(self.cashier_id, total_amount)

            for item in self.cart:
                beverage = item['item']

                base_flavor = self.get_base_flavor(beverage)
                base_scoops = self.get_base_scoops(beverage)
                base_price = self.get_base_price(beverage)

                self.db_manager.add_order_item(order_id, "flavor", base_flavor, base_scoops, base_price)

                toppings, mixins = self.extract_condiments(beverage)

                topping_prices = {"Choco Chips": 75.00, "Sprinkles": 50.00, "Nuts": 100.00, "Fruits": 125.00}
                for topping in toppings:
                    self.db_manager.add_order_item(order_id, "topping", topping, 1, topping_prices[topping])

                mixin_prices = {"Cookies": 150.00, "Brownies": 175.00, "Fudge": 125.00}
                for mixin in mixins:
                    self.db_manager.add_order_item(order_id, "mixin", mixin, 1, mixin_prices[mixin])

            messagebox.showinfo("Order Complete",
                              f"Order #{order_id} completed successfully!\nTotal: LKR {total_amount:.2f}")

            self.cart = []
            self.update_cart_display()
            self.clear_current_item()

        except Exception as e:
            messagebox.showerror("Order Error", f"Failed to complete order: {str(e)}")

    def get_base_flavor(self, beverage):
        while hasattr(beverage, 'beverage'):
            beverage = beverage.beverage
        return beverage.flavor.value.lower()

    def get_base_scoops(self, beverage):
        while hasattr(beverage, 'beverage'):
            beverage = beverage.beverage
        return beverage.scoops

    def get_base_price(self, beverage):
        while hasattr(beverage, 'beverage'):
            beverage = beverage.beverage
        return beverage.cost()

    def extract_condiments(self, beverage):
        toppings = []
        mixins = []

        def traverse(item):
            if hasattr(item, 'beverage'):
                class_name = item.__class__.__name__
                if class_name in ['ChocoChips', 'Sprinkles', 'Nuts', 'Fruits']:
                    topping_map = {
                        'ChocoChips': 'Choco Chips',
                        'Sprinkles': 'Sprinkles',
                        'Nuts': 'Nuts',
                        'Fruits': 'Fruits'
                    }
                    toppings.append(topping_map[class_name])
                elif class_name in ['Cookies', 'Brownies', 'Fudge']:
                    mixins.append(class_name)
                traverse(item.beverage)

        traverse(beverage)
        return toppings, mixins

    def logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to logout?\nAny items in cart will be lost."):
            from ui.login_interface import LoginInterface
            for widget in self.root.winfo_children():
                widget.destroy()
            LoginInterface(self.root)