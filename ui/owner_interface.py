import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime, date
from tkcalendar import DateEntry
from utils.reports import ReportGenerator

class OwnerInterface:
    def __init__(self, root, db_manager):
        self.root = root
        self.db_manager = db_manager
        self.report_generator = ReportGenerator(db_manager)
        self.setup_ui()
        self.refresh_dashboard()

    def setup_ui(self):
        header_frame = tk.Frame(self.root, bg='#8e44ad', height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)

        header_left = tk.Frame(header_frame, bg='#8e44ad')
        header_left.pack(side=tk.LEFT, padx=20, pady=10)

        tk.Label(header_left, text="ScoopMaster - Owner Dashboard",
                font=('Arial', 20, 'bold'), fg='white', bg='#8e44ad').pack()
        tk.Label(header_left, text="Management & Reports",
                font=('Arial', 12), fg='#d2b4de', bg='#8e44ad').pack()

        header_right = tk.Frame(header_frame, bg='#8e44ad')
        header_right.pack(side=tk.RIGHT, padx=20, pady=10)

        logout_btn = tk.Button(header_right, text="Logout",
                              font=('Arial', 12, 'bold'),
                              bg='#e74c3c', fg='white',
                              command=self.logout)
        logout_btn.pack()

        main_container = tk.Frame(self.root, bg='#ecf0f1')
        main_container.pack(fill=tk.BOTH, expand=True)

        left_panel = tk.Frame(main_container, bg='#ecf0f1', width=400)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=10, pady=10)
        left_panel.pack_propagate(False)

        right_panel = tk.Frame(main_container, bg='#ffffff', width=600)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, padx=10, pady=10)
        right_panel.pack_propagate(False)

        self.create_dashboard_section(left_panel)
        self.create_reports_section(left_panel)
        self.create_data_display(right_panel)

    def create_dashboard_section(self, parent):
        dashboard_frame = tk.LabelFrame(parent, text="Real-time Dashboard",
                                       font=('Arial', 14, 'bold'),
                                       bg='#ecf0f1', fg='#2c3e50')
        dashboard_frame.pack(fill=tk.X, pady=10)

        self.summary_frame = tk.Frame(dashboard_frame, bg='#ecf0f1')
        self.summary_frame.pack(fill=tk.X, padx=10, pady=10)

        refresh_btn = tk.Button(dashboard_frame, text="Refresh Dashboard",
                               font=('Arial', 12, 'bold'),
                               bg='#3498db', fg='white',
                               command=self.refresh_dashboard)
        refresh_btn.pack(pady=10)

    def create_reports_section(self, parent):
        reports_frame = tk.LabelFrame(parent, text="Generate Reports",
                                     font=('Arial', 14, 'bold'),
                                     bg='#ecf0f1', fg='#2c3e50')
        reports_frame.pack(fill=tk.X, pady=10)

        # Date selection section
        date_section = tk.Frame(reports_frame, bg='#ecf0f1')
        date_section.pack(fill=tk.X, padx=10, pady=10)

        tk.Label(date_section, text="Select Date:",
                font=('Arial', 12, 'bold'),
                bg='#ecf0f1', fg='#2c3e50').pack(anchor=tk.W)

        # Date picker using tkcalendar
        self.date_picker = DateEntry(date_section, 
                                   width=15, 
                                   background='darkblue',
                                   foreground='white', 
                                   borderwidth=2,
                                   font=('Arial', 12),
                                   date_pattern='yyyy-mm-dd')
        self.date_picker.pack(anchor=tk.W, pady=5)

        # Report sections with view and export options
        self.create_report_sections(reports_frame)

    def create_report_sections(self, parent):
        """Create report sections with both view and export options"""
        reports = [
            ("Sales by Product", self.show_product_sales, self.export_product_sales),
            ("Sales by Cashier", self.show_cashier_sales, self.export_cashier_sales),
            ("Daily Summary", self.show_daily_summary, self.export_daily_summary)
        ]

        for title, view_command, export_command in reports:
            # Create section frame
            section_frame = tk.Frame(parent, bg='#ecf0f1')
            section_frame.pack(fill=tk.X, padx=10, pady=5)

            # Report title
            title_label = tk.Label(section_frame, text=title,
                                 font=('Arial', 12, 'bold'),
                                 bg='#ecf0f1', fg='#2c3e50')
            title_label.pack(anchor=tk.W)

            # Button frame
            button_frame = tk.Frame(section_frame, bg='#ecf0f1')
            button_frame.pack(fill=tk.X, pady=2)

            # View button
            view_btn = tk.Button(button_frame, text="View",
                               font=('Arial', 10, 'bold'),
                               bg='#3498db', fg='white',
                               width=8,
                               command=view_command)
            view_btn.pack(side=tk.LEFT, padx=(0, 5))

            # Export button
            export_btn = tk.Button(button_frame, text="Export Excel",
                                 font=('Arial', 10, 'bold'),
                                 bg='#27ae60', fg='white',
                                 width=12,
                                 command=export_command)
            export_btn.pack(side=tk.LEFT)

    def create_data_display(self, parent):
        display_frame = tk.LabelFrame(parent, text="Report Data",
                                     font=('Arial', 14, 'bold'),
                                     bg='#ffffff', fg='#2c3e50')
        display_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.tree_frame = tk.Frame(display_frame, bg='#ffffff')
        self.tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.data_tree = None

    def refresh_dashboard(self):
        for widget in self.summary_frame.winfo_children():
            widget.destroy()

        today = datetime.now().strftime('%Y-%m-%d')
        summary = self.db_manager.get_daily_summary(today)

        if summary and summary[0]:
            order_count = summary[0]
            total_sales = summary[1]

            metrics = [
                ("Today's Orders", f"{order_count}", "#3498db"),
                ("Today's Revenue", f"LKR {total_sales:.2f}", "#27ae60"),
                ("Avg Order Value", f"LKR {total_sales/order_count:.2f}" if order_count > 0 else "LKR 0.00", "#f39c12")
            ]

            for i, (label, value, color) in enumerate(metrics):
                metric_frame = tk.Frame(self.summary_frame, bg=color, relief=tk.RAISED, borderwidth=2)
                metric_frame.pack(fill=tk.X, pady=5)

                tk.Label(metric_frame, text=label,
                        font=('Arial', 10, 'bold'),
                        bg=color, fg='white').pack(pady=2)
                tk.Label(metric_frame, text=value,
                        font=('Arial', 14, 'bold'),
                        bg=color, fg='white').pack(pady=2)
        else:
            tk.Label(self.summary_frame, text="No sales data for today",
                    font=('Arial', 12), bg='#ecf0f1', fg='#7f8c8d').pack(pady=20)

    def show_product_sales(self):
        date = self.date_picker.get_date().strftime('%Y-%m-%d')
        data = self.db_manager.get_sales_by_product(date)
        self.display_table("Sales by Product", ["Product", "Quantity", "Revenue"], data)

    def show_cashier_sales(self):
        date = self.date_picker.get_date().strftime('%Y-%m-%d')
        data = self.db_manager.get_sales_by_cashier(date)
        self.display_table("Sales by Cashier", ["Cashier", "Orders", "Revenue"], data)

    def show_daily_summary(self):
        date = self.date_picker.get_date().strftime('%Y-%m-%d')
        orders = self.db_manager.get_orders_by_date(date)
        formatted_data = []
        for order in orders:
            formatted_data.append([f"Order #{order[0]}", order[5], f"LKR {order[2]:.2f}", order[3]])
        self.display_table("Daily Orders", ["Order ID", "Cashier", "Amount", "Time"], formatted_data)

    def display_table(self, title, columns, data):
        for widget in self.tree_frame.winfo_children():
            widget.destroy()

        tk.Label(self.tree_frame, text=f"{title} ({self.date_picker.get_date().strftime('%Y-%m-%d')})",
                font=('Arial', 14, 'bold'),
                bg='#ffffff', fg='#2c3e50').pack(pady=10)

        if not data:
            tk.Label(self.tree_frame, text="No data available for selected date",
                    font=('Arial', 12),
                    bg='#ffffff', fg='#7f8c8d').pack(pady=20)
            return

        tree_scroll = tk.Scrollbar(self.tree_frame)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.data_tree = ttk.Treeview(self.tree_frame, yscrollcommand=tree_scroll.set,
                                     columns=columns, show='headings', height=15)
        tree_scroll.config(command=self.data_tree.yview)

        for col in columns:
            self.data_tree.heading(col, text=col)
            self.data_tree.column(col, width=120, anchor=tk.CENTER)

        for row in data:
            if len(columns) == 3:
                formatted_row = [row[0], str(row[1]), f"LKR {row[2]:.2f}" if isinstance(row[2], (int, float)) else row[2]]
            else:
                formatted_row = [str(item) for item in row]
            self.data_tree.insert("", tk.END, values=formatted_row)

        self.data_tree.pack(fill=tk.BOTH, expand=True)

    def export_product_sales(self):
        """Export product sales report to Excel"""
        date = self.date_picker.get_date().strftime('%Y-%m-%d')
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx")],
                initialfile=f"Product_Sales_Report_{date}.xlsx"
            )
            if filename:
                # Get the data
                data = self.db_manager.get_sales_by_product(date)
                # Create a simple export
                self.export_data_to_excel(data, ["Product", "Quantity", "Revenue"], filename, f"Product Sales Report - {date}")
                messagebox.showinfo("Export Complete", f"Product sales report exported successfully to:\n{filename}")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export product sales report:\n{str(e)}")

    def export_cashier_sales(self):
        """Export cashier sales report to Excel"""
        date = self.date_picker.get_date().strftime('%Y-%m-%d')
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx")],
                initialfile=f"Cashier_Sales_Report_{date}.xlsx"
            )
            if filename:
                # Get the data
                data = self.db_manager.get_sales_by_cashier(date)
                # Create a simple export
                self.export_data_to_excel(data, ["Cashier", "Orders", "Revenue"], filename, f"Cashier Sales Report - {date}")
                messagebox.showinfo("Export Complete", f"Cashier sales report exported successfully to:\n{filename}")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export cashier sales report:\n{str(e)}")

    def export_daily_summary(self):
        """Export daily summary report to Excel"""
        date = self.date_picker.get_date().strftime('%Y-%m-%d')
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx")],
                initialfile=f"Daily_Summary_Report_{date}.xlsx"
            )
            if filename:
                # Get the data
                orders = self.db_manager.get_orders_by_date(date)
                formatted_data = []
                for order in orders:
                    formatted_data.append([f"Order #{order[0]}", order[5], f"LKR {order[2]:.2f}", order[3]])
                # Create a simple export
                self.export_data_to_excel(formatted_data, ["Order ID", "Cashier", "Amount", "Time"], filename, f"Daily Summary Report - {date}")
                messagebox.showinfo("Export Complete", f"Daily summary report exported successfully to:\n{filename}")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export daily summary report:\n{str(e)}")

    def export_data_to_excel(self, data, columns, filename, sheet_title):
        """Helper method to export data to Excel"""
        try:
            from openpyxl import Workbook
            wb = Workbook()
            ws = wb.active
            ws.title = "Report"
            
            # Add title
            ws['A1'] = sheet_title
            ws['A1'].font = ws['A1'].font.copy(bold=True, size=14)
            
            # Add headers
            for col_num, column_title in enumerate(columns, 1):
                cell = ws.cell(row=3, column=col_num, value=column_title)
                cell.font = cell.font.copy(bold=True)
            
            # Add data
            for row_num, row_data in enumerate(data, 4):
                for col_num, cell_value in enumerate(row_data, 1):
                    ws.cell(row=row_num, column=col_num, value=cell_value)
            
            # Auto-adjust column widths
            for column in ws.columns:
                max_length = 0
                column_letter = column[0].column_letter
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)
                ws.column_dimensions[column_letter].width = adjusted_width
            
            wb.save(filename)
        except Exception as e:
            raise Exception(f"Excel export failed: {str(e)}")


    def logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            from ui.login_interface import LoginInterface
            for widget in self.root.winfo_children():
                widget.destroy()
            LoginInterface(self.root)