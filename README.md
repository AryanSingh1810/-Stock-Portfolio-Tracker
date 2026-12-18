# Stock Portfolio Tracker

A modern, dark-themed desktop financial dashboard built with Python and Tkinter to manage stock holdings, calculate individual and total portfolio investment values, and export portfolio records to CSV.

---

## Internship Information

- **Organization:** CodeAlpha
- **Program:** Virtual Python Programming Internship
- **Task:** Task 2 — Stock Portfolio Tracker
- **Author:** Aryan Singh

---

## Project Objectives

- Build an intuitive Python GUI application that calculates stock investments using a predefined dictionary of stock prices (without live market APIs).
- Allow users to add, combine, view, and remove stock holdings with real-time automatic calculations.
- Validate user inputs thoroughly to prevent invalid symbols, empty fields, or malformed quantities.
- Export portfolio details and total investment summary cleanly to a `portfolio.csv` file using Python's `csv` module.

---

## Features

- **Predefined Stock Dictionary:** Hardcoded lookup prices for `AAPL` ($180), `TSLA` ($250), `GOOGL` ($140), `MSFT` ($420), and `AMZN` ($190).
- **Modern Dark Navy Dashboard:** Clean financial UI built with Tkinter featuring KPI summary cards, an Add Stock form, a scrollable Portfolio Holdings table, and bottom action controls.
- **Live Summary Cards:** Automatically updates **Total Investment**, **Number of Stocks**, and **Total Stock Quantity** on every change.
- **Duplicate Handling:** Adding an existing stock symbol automatically combines the quantity and recalculates its investment value.
- **Per-Row Removal & Clear All:** Remove individual stocks via the **Remove** button or clear the entire portfolio with confirmation.
- **Strict Input Validation:** Case-insensitive symbol lookup, positive integer quantity enforcement, empty-field detection, and clear error dialogs.
- **CSV Export:** Saves `Stock Symbol`, `Stock Price`, `Quantity`, `Investment Value`, and `Total Portfolio Investment` to `portfolio.csv`.

---

## Technologies Used

- **Python 3**
- **Tkinter** (Standard GUI toolkit)
- **CSV Module** (`csv` standard library for structured file export)
- **OS Module** (`os` standard library for reliable file paths)

---

## Python Concepts Implemented

- **Variables & Data Types:** Strings, integers, booleans, and formatted currency strings.
- **Dictionaries:** Storing predefined `stock_prices` and individual holding records.
- **Lists:** Managing the dynamic `portfolio` collection of stock entries.
- **Functions:** Modular helper functions (`validate_stock_input`, `calculate_investment`, `add_or_update_stock`, `remove_stock`, `calculate_portfolio_summary`, `save_portfolio_to_csv`).
- **Conditional Statements:** Input validation checks, duplicate detection, and empty-portfolio guards.
- **Loops:** Iterating over portfolio entries for totals, duplicate merging, CSV writing, and table rendering.
- **Arithmetic Operations:** Computing `Stock Price * Quantity` and summing portfolio totals.
- **File Handling:** Writing structured rows and summary totals to `portfolio.csv`.
- **GUI Programming:** Tkinter frames, grid/pack layouts, `StringVar`, scrollable `Canvas`, event bindings, and `messagebox` dialogs.

---

## Installation Instructions

1. Ensure **Python 3.8+** is installed (Tkinter is included with standard Python installations on Windows and macOS; on Linux, install `python3-tk` if needed).
2. Clone or download this repository:
   ```bash
   git clone <your-repository-url>
   cd Stock_Portfolio_Tracker
   ```
3. *(Optional)* Verify dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *(All required modules are part of Python's standard library.)*

---

## How to Run the Application

Run the main script from inside the `Stock_Portfolio_Tracker` directory:

```bash
python main.py
```

### Running in VS Code
1. Open the `Stock_Portfolio_Tracker` folder in VS Code.
2. Open `main.py`.
3. Click the **Run Python File** (▶) button in the top-right corner, or run `python main.py` in the integrated terminal.

---

## Example Calculations

Formulae used:
- **Individual Stock Investment** = `Stock Price × Quantity`
- **Total Portfolio Investment** = `Sum of all Individual Stock Investments`

| Stock | Price | Quantity | Investment |
| :--- | :---: | :---: | :---: |
| AAPL | $180 | 5 | $900 |
| TSLA | $250 | 2 | $500 |
| GOOGL | $140 | 3 | $420 |

**Total Investment:** `$900 + $500 + $420 = $1,820`

---

## Screenshots

> Add screenshots of the running dashboard and exported `portfolio.csv` here before final GitHub submission:
>
> - `screenshots/dashboard.png` — Main Stock Portfolio Tracker Dashboard
> - `screenshots/csv_export.png` — Exported `portfolio.csv` Output

---

## Project Structure

```text
Stock_Portfolio_Tracker/
│
├── main.py              # Complete application logic and Tkinter GUI
├── requirements.txt     # Dependency notes (standard library only)
├── README.md            # Project documentation
└── portfolio.csv        # Generated automatically when saving portfolio
```

---

## Author

**Aryan Singh**  
CodeAlpha Python Programming Intern
