# ScoopMaster POS System

A comprehensive Point of Sale (POS) system for Frosty Bites ice cream shop, built using Python and tkinter. The system implements the decorator pattern for flexible order customization and provides full management capabilities.

## Features

### Advanced Cart-Based Ordering System
- **Multiple Ice Cream Orders**: Build and add multiple different ice creams to cart
- **Ice Cream Flavor Selection**: Choose from Vanilla, Chocolate, Strawberry, and Mango
- **Flexible Scoop Count**: Select 1-5 scoops with automatic price calculation per item
- **Toppings**: Add Choco Chips, Sprinkles, Nuts, and Fruits to each ice cream
- **Mix-ins**: Include Cookies, Brownies, and Fudge to each ice cream
- **Shopping Cart**: Add multiple customized ice creams to cart before checkout
- **Real-time Pricing**: Dynamic price updates in Sri Lankan Rupees (LKR)
- **Cart Management**: Remove items, clear cart, view itemized totals

### Cashier Interface
- **Touch-friendly Design**: Large buttons optimized for quick order entry
- **Multiple Cashier Support**: Individual login system for each cashier
- **Order Management**: Complete order processing with receipt generation
- **Database Integration**: All orders automatically saved to database

### Owner/Management Dashboard
- **Real-time Reporting**: Live dashboard with today's key metrics
- **Sales Analytics**: Detailed reports by product and cashier performance
- **Date-based Reports**: Historical data analysis for any selected date
- **Excel Export**: Professional formatted reports export capability
- **Order History**: Complete transaction logs with detailed breakdowns

## Technical Architecture

### Decorator Pattern Implementation
The system uses the decorator pattern for flexible order customization:

```
Beverage (Abstract Base Class)
├── Vanilla, Chocolate, Strawberry, Mango (Concrete Classes)
└── CondimentDecorator (Base Decorator)
    ├── Toppings: ChocoChips, Sprinkles, Nuts, Fruits
    └── Mix-ins: Cookies, Brownies, Fudge
```

### Technology Stack
- **Frontend**: Python tkinter (GUI framework)
- **Database**: SQLite (embedded database)
- **Reports**: openpyxl (Excel export functionality)
- **Architecture**: Object-Oriented Programming with Decorator Pattern

## Installation and Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or extract the project files**
2. **Navigate to the project directory**
   ```bash
   cd scoop_master
   ```

3. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   python main.py
   ```

## Usage Instructions

### Starting the Application
1. Run `python main.py` to launch the application
2. The login screen will appear with cashier selection

### Cashier Login
**Test Cashiers Available:**
- Kasun Perera (PIN: 1234)
- Sanduni Silva (PIN: 1234)
- Nimal Fernando (PIN: 1234)
- Priya Jayasinghe (PIN: 1234)
- Manager (PIN: 0000) - for owner access

### Processing Orders (Cashier Mode)
1. **Build Ice Cream**:
   - Select flavor (Vanilla, Chocolate, Strawberry, Mango)
   - Choose scoop count (1-5)
   - Add toppings (optional): Choco Chips, Sprinkles, Nuts, Fruits
   - Add mix-ins (optional): Cookies, Brownies, Fudge
2. **Add to Cart**: Click "Add to Cart" to add the customized ice cream
3. **Repeat for Multiple Items**: Build additional ice creams as needed
4. **Cart Management**:
   - View all items in shopping cart
   - Double-click items to remove from cart
   - View running total in LKR
5. **Complete Order**: Click "Complete Order" to finalize entire cart

### Owner Dashboard Access
1. Use "Owner Login" button with Manager PIN (0000)
2. **Dashboard Features:**
   - View real-time sales metrics
   - Generate product sales reports
   - Analyze cashier performance
   - Export reports to Excel format

### Report Generation
1. **Select Date**: Choose date for report generation
2. **Report Types:**
   - Sales by Product: Revenue and quantity by ice cream items
   - Sales by Cashier: Performance metrics per cashier
   - Daily Summary: Complete order history for selected date
3. **Excel Export**: Save formatted reports to Excel files

## File Structure
```
scoop_master/
├── main.py                 # Application entry point
├── models/                 # Decorator pattern implementation
│   ├── beverage.py        # Base classes and ice cream flavors
│   └── decorators.py      # Topping and mix-in decorators
├── database/              # Database layer
│   ├── db_manager.py      # Database operations
│   └── schema.sql         # Database structure
├── ui/                    # User interface components
│   ├── login_interface.py    # Login screen
│   ├── cashier_interface.py  # POS ordering interface
│   └── owner_interface.py    # Management dashboard
├── utils/                 # Utility functions
│   └── reports.py         # Excel report generation
├── requirements.txt       # Python dependencies
└── README.md             # This documentation
```

## Testing the System

### Test Decorator Pattern
```bash
python test_decorator.py
```

### Test Database Operations
The database will be automatically initialized with sample data on first run, including test products, toppings, mix-ins, and cashier accounts.

### Sample Order Flow
1. Login as "Kasun Perera" with PIN "1234"
2. **Build First Ice Cream:**
   - Select "Vanilla" flavor
   - Choose "2 scoops"
   - Add "Choco Chips" topping
   - Click "Add to Cart" (LKR 775.00)
3. **Build Second Ice Cream:**
   - Select "Mango" flavor
   - Choose "1 scoop"
   - Add "Nuts" and "Fruits" toppings
   - Add "Brownies" mix-in
   - Click "Add to Cart" (LKR 700.00)
4. **Review Cart:** Total: LKR 1,475.00 for 2 ice creams
5. **Complete Order:** Process entire cart at once

## System Requirements

### Minimum Requirements
- Python 3.7+
- 100MB free disk space
- 512MB RAM
- 1024x768 screen resolution

### Recommended Requirements
- Python 3.9+
- 500MB free disk space
- 1GB RAM
- 1366x768 or higher resolution (for optimal UI experience)

## Database Schema

The system uses SQLite with the following tables:
- **products**: Ice cream flavors and base prices
- **toppings**: Available toppings with individual prices
- **mixins**: Available mix-ins with individual prices
- **cashiers**: Cashier accounts with PIN authentication
- **orders**: Order records with cashier and total amount
- **order_items**: Detailed line items for each order

## Troubleshooting

### Common Issues

1. **Application won't start**
   - Ensure Python 3.7+ is installed
   - Verify virtual environment is activated
   - Check all dependencies are installed with `pip install -r requirements.txt`

2. **Database errors**
   - Delete `scoop_master.db` file and restart the application
   - Ensure write permissions in the application directory

3. **Excel export fails**
   - Verify openpyxl package is installed
   - Check file permissions in the target directory
   - Ensure the target file is not open in Excel

### Support
For technical issues or questions about the system, please refer to the implementation guide or contact the development team.

## License
This project is developed for educational purposes as part of the ScoopMaster POS system implementation.