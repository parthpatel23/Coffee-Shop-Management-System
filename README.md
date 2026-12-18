# ☕ Coffee Shop Management System

A menu-driven Python console app for a coffee shop ("Skybean Cafe"). It handles billing, menu management and simple sales charts, storing everything in CSV files with **pandas** and plotting with **Matplotlib**.

## Features

- **Billing** – take a customer's order across six cup sizes (Short, Tall, Grande, Venti, Solo, Doppio), calculate the total and print a bill
- **Menu management** – add a new item, remove an item, or update an item's prices
- **Records** – every order is saved to the customer and transaction files
- **Data visualization** – bar charts of item prices for each size, and of items purchased
- **Read CSV files** – view the menu, customer and transaction tables in the terminal

## Screenshots

**Menu prices (Grande)**

![Menu prices chart](screenshots/menu-prices.png)

**Items purchased**

![Items purchased chart](screenshots/items-purchased.png)

**Sample bill**

```
-----------------------------------------------------------------------------
                                   BILL
-----------------------------------------------------------------------------
BILL DATE:  18/12/2026
-----------------------------------------------------------------------------
Customer Name:  Test User
Item Name:  Flat White
Number Of Items:  2
Cost Of Short:  240.0
Cost Of Grande:  300.0
-----------------------------------------------------------------------------
TOTAL COST:  540.0
-----------------------------------------------------------------------------
```

## Tech Stack

- Python 3
- pandas (CSV storage and data handling)
- Matplotlib (charts)

## Getting Started

```bash
git clone https://github.com/parthpatel23/Coffee-Shop-Management-System.git
cd Coffee-Shop-Management-System
pip install pandas matplotlib
python Final.py
```

Then choose an option from the main menu:

```
--> 1. START THE BILLING PROCESS.
--> 2. ADD A NEW ITEM.
--> 3. REMOVE AN EXISTING ITEM.
--> 4. UPDATE PRICE FOR EXISTING ITEM.
--> 5. DATA VISUALIZATION.
--> 6. READ CSV FILE.
--> 7. EXIT.
```

## Data Files

| File | What it stores |
| --- | --- |
| `Menu.csv` | Items and their price for each cup size |
| `Customer.csv` | Orders: customer name, phone and quantities per size |
| `Transaction.csv` | Bills: item, customer, date, total cost and item count |

> The customer and transaction records in this repo are **sample data** — the names and phone numbers are made up.

## Author

**Parth Patel** — Full-Stack Developer
Portfolio: https://parthpatel23.github.io · GitHub: [@parthpatel23](https://github.com/parthpatel23)
