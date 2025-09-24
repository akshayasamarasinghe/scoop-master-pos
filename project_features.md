## Technology 

* Python Desktop application
* User interface using `tkinter`
* Simple SQL database using sqlite
* Do no use any advance python features. Use simple object oriented python code.
* DO NOT put any comments in the code.

## Background

A user-friendly digital solution named ‘ScoopMaster’
is proposed, Ice Cream Ordering System for Frosty
Bites. This system is designed to digitize and simplify
the in-store ordering process, allowing customers to
customize their ice cream by selecting flavors, scoop
counts, toppings, and mix-ins. With real-time price
updates and a structured interface, the system aims
to enhance customer satisfaction and streamline
operational efficiency.

## Features

* Choose from a variety of base flavors (e.g.Vanilla, Chocolate, Strawberry, Mango)
* Select number of scoops (1 to 5) with automatic price updates
* Add toppings like Choco Chips, Sprinkles, Nuts, and Fruits
* Include mix-ins such as Cookies, Brownies, and Fudge
* Display total price dynamically as selections are made
* Cashier should be able to place the order and system should generate final bill with detailed itemized breakdown
* System can have multiple cashiers, so when using this POS application they can select the cashier name and then login. 
* Orders should be recoreded in the databases. 
* Owner should be able to generate reports end of the day. Total sales by product, total sales by cashier, etc. Please comeup with few useful such reports. 
* Owner should be able to view the report realtime or he can export that to a excel format. 
* Cashier view should be touch friendly and cashier should be able to quickly place the order

## Implementation details

* Application should utilize object orienced principles when developing the backend data model. Use decorator pattern when implementing this. Refer the decorator_pattern.jpeg for sample UML diagram
* List of products, topping, mixing and all other relavent details need to be in sql database.
