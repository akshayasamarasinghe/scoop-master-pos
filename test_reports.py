from database.db_manager import DatabaseManager
from utils.reports import ReportGenerator
from datetime import datetime

def test_reports():
    print("Testing ScoopMaster Reporting System")
    print("=" * 40)

    db = DatabaseManager()
    db.insert_sample_data()

    print("Creating test orders...")
    cashier_id = db.authenticate_cashier("John Smith", "1234")
    if cashier_id:
        order1_id = db.create_order(cashier_id, 8.25)
        db.add_order_item(order1_id, "flavor", "Vanilla", 2, 7.00)
        db.add_order_item(order1_id, "topping", "Choco Chips", 1, 0.75)
        db.add_order_item(order1_id, "topping", "Sprinkles", 1, 0.50)

        order2_id = db.create_order(cashier_id, 12.50)
        db.add_order_item(order2_id, "flavor", "Mango", 3, 12.00)
        db.add_order_item(order2_id, "mixin", "Fudge", 1, 1.25)

        print(f"Created test orders: #{order1_id} and #{order2_id}")

    today = datetime.now().strftime('%Y-%m-%d')

    print("\nTesting database queries:")
    summary = db.get_daily_summary(today)
    print(f"Daily summary: {summary}")

    product_sales = db.get_sales_by_product(today)
    print(f"Product sales: {len(product_sales)} items")

    cashier_sales = db.get_sales_by_cashier(today)
    print(f"Cashier sales: {len(cashier_sales)} entries")

    print("\nTesting Excel export...")
    report_gen = ReportGenerator(db)
    filename = f"test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"

    try:
        report_gen.export_to_excel(today, filename)
        print(f"Excel report generated successfully: {filename}")
    except Exception as e:
        print(f"Excel export failed: {e}")

    print("\nReport testing completed!")

if __name__ == "__main__":
    test_reports()