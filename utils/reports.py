import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from datetime import datetime

class ReportGenerator:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def export_to_excel(self, date, filename):
        workbook = openpyxl.Workbook()

        self.create_summary_sheet(workbook, date)
        self.create_product_sales_sheet(workbook, date)
        self.create_cashier_sales_sheet(workbook, date)
        self.create_orders_sheet(workbook, date)

        if 'Sheet' in workbook.sheetnames:
            workbook.remove(workbook['Sheet'])

        workbook.save(filename)

    def create_summary_sheet(self, workbook, date):
        ws = workbook.active
        ws.title = "Daily Summary"

        ws['A1'] = "ScoopMaster Daily Summary Report"
        ws['A2'] = f"Date: {date}"
        ws['A3'] = f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

        summary = self.db_manager.get_daily_summary(date)
        if summary and summary[0]:
            order_count = summary[0]
            total_sales = summary[1]
            avg_order = total_sales / order_count if order_count > 0 else 0

            ws['A5'] = "Metric"
            ws['B5'] = "Value"

            metrics = [
                ("Total Orders", order_count),
                ("Total Revenue", f"LKR {total_sales:.2f}"),
                ("Average Order Value", f"LKR {avg_order:.2f}")
            ]

            for i, (metric, value) in enumerate(metrics, 6):
                ws[f'A{i}'] = metric
                ws[f'B{i}'] = value

        self.apply_header_style(ws, ['A1', 'A5', 'B5'])

    def create_product_sales_sheet(self, workbook, date):
        ws = workbook.create_sheet("Product Sales")

        headers = ['Product', 'Quantity Sold', 'Total Revenue']
        for col, header in enumerate(headers, 1):
            ws.cell(row=1, column=col, value=header)

        data = self.db_manager.get_sales_by_product(date)
        for row, (product, quantity, revenue) in enumerate(data, 2):
            ws.cell(row=row, column=1, value=product)
            ws.cell(row=row, column=2, value=quantity)
            ws.cell(row=row, column=3, value=f"LKR {revenue:.2f}")

        self.apply_header_style(ws, [f'{chr(65+i)}1' for i in range(3)])

    def create_cashier_sales_sheet(self, workbook, date):
        ws = workbook.create_sheet("Cashier Performance")

        headers = ['Cashier', 'Orders Processed', 'Total Sales']
        for col, header in enumerate(headers, 1):
            ws.cell(row=1, column=col, value=header)

        data = self.db_manager.get_sales_by_cashier(date)
        for row, (cashier, orders, sales) in enumerate(data, 2):
            ws.cell(row=row, column=1, value=cashier)
            ws.cell(row=row, column=2, value=orders)
            ws.cell(row=row, column=3, value=f"LKR {sales:.2f}")

        self.apply_header_style(ws, [f'{chr(65+i)}1' for i in range(3)])

    def create_orders_sheet(self, workbook, date):
        ws = workbook.create_sheet("Order Details")

        headers = ['Order ID', 'Cashier', 'Amount', 'Date/Time', 'Status']
        for col, header in enumerate(headers, 1):
            ws.cell(row=1, column=col, value=header)

        orders = self.db_manager.get_orders_by_date(date)
        for row, order in enumerate(orders, 2):
            ws.cell(row=row, column=1, value=f"#{order[0]}")
            ws.cell(row=row, column=2, value=order[5])
            ws.cell(row=row, column=3, value=f"LKR {order[2]:.2f}")
            ws.cell(row=row, column=4, value=order[3])
            ws.cell(row=row, column=5, value=order[4])

        self.apply_header_style(ws, [f'{chr(65+i)}1' for i in range(5)])

    def apply_header_style(self, worksheet, cells):
        header_font = Font(bold=True, color="FFFFFF")
        header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
        center_alignment = Alignment(horizontal="center", vertical="center")

        for cell in cells:
            worksheet[cell].font = header_font
            worksheet[cell].fill = header_fill
            worksheet[cell].alignment = center_alignment

        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter
            for cell in column:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = min(max_length + 2, 50)
            worksheet.column_dimensions[column_letter].width = adjusted_width