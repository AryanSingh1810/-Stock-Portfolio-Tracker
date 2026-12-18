import csv
import os
import tkinter as tk
from tkinter import messagebox


stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190,
}

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CSV_PATH = os.path.join(BASE_DIR, "portfolio.csv")


def validate_stock_input(symbol_input, quantity_input, prices_dict=None):
    """Validate user-entered stock symbol and quantity.

    Args:
        symbol_input (str): Raw stock symbol text entered by the user.
        quantity_input (str): Raw quantity text entered by the user.
        prices_dict (dict, optional): Dictionary of supported stock prices.

    Returns:
        tuple: (is_valid (bool), result_or_error (tuple or str))
               When valid, returns (True, (normalized_symbol, quantity_int)).
               When invalid, returns (False, error_message).
    """
    if prices_dict is None:
        prices_dict = stock_prices

    symbol = str(symbol_input).strip().upper()
    quantity_text = str(quantity_input).strip()
    if not symbol:
        return False, "Please enter a stock symbol (e.g., AAPL, TSLA)."

    if not quantity_text:
        return False, "Please enter a stock quantity."

    if symbol not in prices_dict:
        available = ", ".join(prices_dict.keys())
        return (
            False,
            f"Stock symbol '{symbol}' is not available.\n"
            f"Supported stocks: {available}",
        )

   
    try:
        quantity = int(quantity_text)
    except ValueError:
        return False, "Quantity must be a valid whole number (e.g., 5)."

    if quantity <= 0:
        return False, "Quantity must be greater than zero."

    return True, (symbol, quantity)


def calculate_investment(price, quantity):
    """Calculate the investment value of a single stock holding.

    Formula: Individual Stock Investment = Stock Price * Quantity
    """
    return price * quantity


def add_or_update_stock(portfolio, symbol, quantity, prices_dict=None):
    """Add a new stock entry or combine quantity if the symbol already exists.

    Args:
        portfolio (list): List of portfolio entry dictionaries.
        symbol (str): Validated uppercase stock symbol.
        quantity (int): Validated positive integer quantity.
        prices_dict (dict, optional): Predefined stock price dictionary.

    Returns:
        str: Action taken ('added' or 'updated').
    """
    if prices_dict is None:
        prices_dict = stock_prices

    price = prices_dict[symbol]

   
    for item in portfolio:
        if item["symbol"] == symbol:
            item["quantity"] += quantity
            item["investment"] = calculate_investment(price, item["quantity"])
            return "updated"

    new_entry = {
        "symbol": symbol,
        "price": price,
        "quantity": quantity,
        "investment": calculate_investment(price, quantity),
    }
    portfolio.append(new_entry)
    return "added"


def remove_stock(portfolio, symbol):
    """Remove a stock entry from the portfolio list by its symbol.

    Returns:
        bool: True if a matching entry was removed, False otherwise.
    """
    for index, item in enumerate(portfolio):
        if item["symbol"] == symbol:
            portfolio.pop(index)
            return True
    return False


def calculate_portfolio_summary(portfolio):
    """Calculate overall portfolio metrics from the list of stock holdings.

    Returns:
        dict: Contains 'total_investment', 'num_stocks', and 'total_quantity'.
    """
    total_investment = 0
    total_quantity = 0

    for item in portfolio:
        total_investment += item["investment"]
        total_quantity += item["quantity"]

    return {
        "total_investment": total_investment,
        "num_stocks": len(portfolio),
        "total_quantity": total_quantity,
    }


def save_portfolio_to_csv(portfolio, filepath=DEFAULT_CSV_PATH):
    """Save the current portfolio records and total investment to a CSV file.

    Uses Python's built-in csv module.

    Args:
        portfolio (list): List of stock dictionaries.
        filepath (str): Target CSV file path.

    Returns:
        tuple: (success (bool), message (str))
    """
    if not portfolio:
        return False, "Your portfolio is empty. Add at least one stock before saving."

    summary = calculate_portfolio_summary(portfolio)
    total_investment = summary["total_investment"]
    total_quantity = summary["total_quantity"]

    headers = [
        "Stock Symbol",
        "Stock Price",
        "Quantity",
        "Investment Value",
        "Total Portfolio Investment",
    ]

    try:
        with open(filepath, mode="w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(headers)

            for item in portfolio:
                writer.writerow([
                    item["symbol"],
                    f"${item['price']:,}",
                    item["quantity"],
                    f"${item['investment']:,}",
                    "",
                ])

            writer.writerow([
                "TOTAL",
                "-",
                total_quantity,
                f"${total_investment:,}",
                f"${total_investment:,}",
            ])

        return True, f"Portfolio saved successfully to:\n{filepath}"
    except OSError as error:
        return False, f"Failed to save portfolio file:\n{error}"



class StockPortfolioApp:
    """Modern dark-navy dashboard GUI for tracking stock investments."""

   
    BG_MAIN = "#0A192F"
    BG_CARD = "#112240"
    BG_SURFACE = "#172A45"
    BG_ROW_ALT = "#132743"
    BG_INPUT = "#0D213F"
    BORDER_COLOR = "#233554"

    TEXT_WHITE = "#F8FAFC"
    TEXT_MUTED = "#94A3B8"
    TEXT_CYAN = "#64FFDA"

    ACCENT_BLUE = "#2563EB"
    ACCENT_BLUE_HOVER = "#1D4ED8"
    ACCENT_TEAL = "#0EA5E9"
    ACCENT_TEAL_HOVER = "#0284C7"
    DANGER_RED = "#DC2626"
    DANGER_RED_HOVER = "#B91C1C"

    def __init__(self, root):
        """Initialize the main window, state, and dashboard widgets."""
        self.root = root
        self.root.title("Stock Portfolio Tracker - CodeAlpha Internship")
        self.root.geometry("920x700")
        self.root.minsize(820, 620)
        self.root.configure(bg=self.BG_MAIN)

       
        self.portfolio = []

       
        self.symbol_var = tk.StringVar()
        self.quantity_var = tk.StringVar()
        self.status_var = tk.StringVar(
            value="Ready. Enter a supported stock symbol and quantity to begin."
        )

        self.total_investment_var = tk.StringVar(value="$0")
        self.num_stocks_var = tk.StringVar(value="0")
        self.total_quantity_var = tk.StringVar(value="0")
        self.footer_total_var = tk.StringVar(value="$0")

        self._build_ui()
        self._refresh_dashboard()

    def _build_ui(self):
        """Assemble all sections of the financial dashboard layout."""
        container = tk.Frame(self.root, bg=self.BG_MAIN, padx=24, pady=20)
        container.pack(fill=tk.BOTH, expand=True)

        self._build_header(container)
        self._build_summary_cards(container)
        self._build_add_stock_section(container)
        self._build_portfolio_table(container)
        self._build_bottom_section(container)

    def _build_header(self, parent):
        """Create the top title and subtitle banner."""
        header_frame = tk.Frame(parent, bg=self.BG_MAIN)
        header_frame.pack(fill=tk.X, pady=(0, 16))

        left_header = tk.Frame(header_frame, bg=self.BG_MAIN)
        left_header.pack(side=tk.LEFT, fill=tk.X, expand=True)

        title_label = tk.Label(
            left_header,
            text="STOCK PORTFOLIO TRACKER",
            font=("Segoe UI", 22, "bold"),
            fg=self.TEXT_WHITE,
            bg=self.BG_MAIN,
            anchor="w",
        )
        title_label.pack(anchor="w")

        subtitle_label = tk.Label(
            left_header,
            text="Manage and calculate your stock investments.",
            font=("Segoe UI", 11),
            fg=self.TEXT_CYAN,
            bg=self.BG_MAIN,
            anchor="w",
        )
        subtitle_label.pack(anchor="w", pady=(2, 0))

        badge_label = tk.Label(
            header_frame,
            text="CodeAlpha • Task 2",
            font=("Segoe UI", 9, "bold"),
            fg=self.TEXT_CYAN,
            bg=self.BG_SURFACE,
            padx=12,
            pady=6,
            highlightthickness=1,
            highlightbackground=self.BORDER_COLOR,
        )
        badge_label.pack(side=tk.RIGHT, anchor="n", pady=4)

    def _build_summary_cards(self, parent):
        """Create the 3 KPI summary cards across the top of the dashboard."""
        cards_frame = tk.Frame(parent, bg=self.BG_MAIN)
        cards_frame.pack(fill=tk.X, pady=(0, 16))

        for col in range(3):
            cards_frame.columnconfigure(col, weight=1, uniform="summary_card")

        self._create_kpi_card(
            cards_frame,
            col=0,
            title="TOTAL INVESTMENT",
            value_var=self.total_investment_var,
            accent=self.TEXT_CYAN,
            padx=(0, 8),
        )
        self._create_kpi_card(
            cards_frame,
            col=1,
            title="NUMBER OF STOCKS",
            value_var=self.num_stocks_var,
            accent=self.TEXT_WHITE,
            padx=(4, 4),
        )
        self._create_kpi_card(
            cards_frame,
            col=2,
            title="TOTAL STOCK QUANTITY",
            value_var=self.total_quantity_var,
            accent=self.TEXT_WHITE,
            padx=(8, 0),
        )

    def _create_kpi_card(self, parent, col, title, value_var, accent, padx):
        """Helper to construct a styled summary card."""
        card = tk.Frame(
            parent,
            bg=self.BG_CARD,
            padx=18,
            pady=14,
            highlightthickness=1,
            highlightbackground=self.BORDER_COLOR,
        )
        card.grid(row=0, column=col, sticky="nsew", padx=padx)

        tk.Label(
            card,
            text=title,
            font=("Segoe UI", 9, "bold"),
            fg=self.TEXT_MUTED,
            bg=self.BG_CARD,
            anchor="w",
        ).pack(anchor="w")

        tk.Label(
            card,
            textvariable=value_var,
            font=("Segoe UI", 22, "bold"),
            fg=accent,
            bg=self.BG_CARD,
            anchor="w",
        ).pack(anchor="w", pady=(6, 0))

    def _build_add_stock_section(self, parent):
        """Create the Add Stock form card with symbol, quantity, and button."""
        section = tk.Frame(
            parent,
            bg=self.BG_CARD,
            padx=18,
            pady=16,
            highlightthickness=1,
            highlightbackground=self.BORDER_COLOR,
        )
        section.pack(fill=tk.X, pady=(0, 16))

        # Section header and reference ticker prices
        top_row = tk.Frame(section, bg=self.BG_CARD)
        top_row.pack(fill=tk.X, pady=(0, 10))

        tk.Label(
            top_row,
            text="Add Stock to Portfolio",
            font=("Segoe UI", 12, "bold"),
            fg=self.TEXT_WHITE,
            bg=self.BG_CARD,
        ).pack(side=tk.LEFT)

        available_text = "Available: " + "  |  ".join(
            f"{sym} (${price})" for sym, price in stock_prices.items()
        )
        tk.Label(
            top_row,
            text=available_text,
            font=("Segoe UI", 9),
            fg=self.TEXT_CYAN,
            bg=self.BG_CARD,
        ).pack(side=tk.RIGHT)

        # Input controls row
        form_row = tk.Frame(section, bg=self.BG_CARD)
        form_row.pack(fill=tk.X)

        # Stock Symbol Input
        symbol_group = tk.Frame(form_row, bg=self.BG_CARD)
        symbol_group.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 12))

        tk.Label(
            symbol_group,
            text="Stock Symbol",
            font=("Segoe UI", 9, "bold"),
            fg=self.TEXT_MUTED,
            bg=self.BG_CARD,
        ).pack(anchor="w", pady=(0, 4))

        self.symbol_entry = tk.Entry(
            symbol_group,
            textvariable=self.symbol_var,
            font=("Segoe UI", 11),
            bg=self.BG_INPUT,
            fg=self.TEXT_WHITE,
            insertbackground=self.TEXT_CYAN,
            relief=tk.FLAT,
            highlightthickness=1,
            highlightbackground=self.BORDER_COLOR,
            highlightcolor=self.TEXT_CYAN,
        )
        self.symbol_entry.pack(fill=tk.X, ipady=7)
        self.symbol_entry.bind("<Return>", lambda _event: self.quantity_entry.focus_set())

        # Quantity Input
        qty_group = tk.Frame(form_row, bg=self.BG_CARD)
        qty_group.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 14))

        tk.Label(
            qty_group,
            text="Quantity",
            font=("Segoe UI", 9, "bold"),
            fg=self.TEXT_MUTED,
            bg=self.BG_CARD,
        ).pack(anchor="w", pady=(0, 4))

        self.quantity_entry = tk.Entry(
            qty_group,
            textvariable=self.quantity_var,
            font=("Segoe UI", 11),
            bg=self.BG_INPUT,
            fg=self.TEXT_WHITE,
            insertbackground=self.TEXT_CYAN,
            relief=tk.FLAT,
            highlightthickness=1,
            highlightbackground=self.BORDER_COLOR,
            highlightcolor=self.TEXT_CYAN,
        )
        self.quantity_entry.pack(fill=tk.X, ipady=7)
        self.quantity_entry.bind("<Return>", lambda _event: self.handle_add_stock())

        # ADD STOCK Button
        btn_group = tk.Frame(form_row, bg=self.BG_CARD)
        btn_group.pack(side=tk.RIGHT, anchor="s")

        self.add_btn = tk.Button(
            btn_group,
            text="ADD STOCK",
            command=self.handle_add_stock,
            font=("Segoe UI", 10, "bold"),
            bg=self.ACCENT_BLUE,
            fg=self.TEXT_WHITE,
            activebackground=self.ACCENT_BLUE_HOVER,
            activeforeground=self.TEXT_WHITE,
            relief=tk.FLAT,
            cursor="hand2",
            padx=22,
            pady=8,
        )
        self.add_btn.pack(pady=(18, 0))

        # Live inline status message bar
        tk.Label(
            section,
            textvariable=self.status_var,
            font=("Segoe UI", 9),
            fg=self.TEXT_MUTED,
            bg=self.BG_CARD,
            anchor="w",
        ).pack(fill=tk.X, pady=(10, 0))

    def _build_portfolio_table(self, parent):
        """Create the scrollable Portfolio Table card with 5 aligned columns."""
        table_card = tk.Frame(
            parent,
            bg=self.BG_CARD,
            padx=18,
            pady=14,
            highlightthickness=1,
            highlightbackground=self.BORDER_COLOR,
        )
        table_card.pack(fill=tk.BOTH, expand=True, pady=(0, 16))

        tk.Label(
            table_card,
            text="Portfolio Holdings",
            font=("Segoe UI", 12, "bold"),
            fg=self.TEXT_WHITE,
            bg=self.BG_CARD,
            anchor="w",
        ).pack(fill=tk.X, pady=(0, 10))

        # Fixed table header row
        header_row = tk.Frame(table_card, bg=self.BG_SURFACE, pady=10, padx=8)
        header_row.pack(fill=tk.X)
        self._configure_table_columns(header_row)

        columns = [
            ("Stock Symbol", "w"),
            ("Stock Price", "e"),
            ("Quantity", "e"),
            ("Investment Value", "e"),
            ("Action", "center"),
        ]
        for idx, (col_title, anchor_dir) in enumerate(columns):
            tk.Label(
                header_row,
                text=col_title.upper(),
                font=("Segoe UI", 9, "bold"),
                fg=self.TEXT_CYAN,
                bg=self.BG_SURFACE,
                anchor=anchor_dir,
            ).grid(row=0, column=idx, sticky="ew", padx=8)

        # Scrollable container for table rows
        scroll_wrapper = tk.Frame(table_card, bg=self.BG_CARD)
        scroll_wrapper.pack(fill=tk.BOTH, expand=True)

        self.table_canvas = tk.Canvas(
            scroll_wrapper,
            bg=self.BG_CARD,
            highlightthickness=0,
        )
        scrollbar = tk.Scrollbar(
            scroll_wrapper,
            orient=tk.VERTICAL,
            command=self.table_canvas.yview,
        )
        self.rows_frame = tk.Frame(self.table_canvas, bg=self.BG_CARD)

        self.rows_frame.bind(
            "<Configure>",
            lambda _e: self.table_canvas.configure(
                scrollregion=self.table_canvas.bbox("all")
            ),
        )
        self.canvas_window = self.table_canvas.create_window(
            (0, 0), window=self.rows_frame, anchor="nw"
        )
        self.table_canvas.bind(
            "<Configure>",
            lambda e: self.table_canvas.itemconfig(self.canvas_window, width=e.width),
        )
        self.table_canvas.configure(yscrollcommand=scrollbar.set)

        self.table_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def _configure_table_columns(self, frame):
        """Apply consistent column proportions across header and data rows."""
        weights = [2, 2, 2, 2, 2]
        for col_idx, weight in enumerate(weights):
            frame.columnconfigure(col_idx, weight=weight, uniform="portfolio_col")

    def _build_bottom_section(self, parent):
        """Create the bottom total display and SAVE / CLEAR action buttons."""
        bottom_card = tk.Frame(
            parent,
            bg=self.BG_CARD,
            padx=18,
            pady=14,
            highlightthickness=1,
            highlightbackground=self.BORDER_COLOR,
        )
        bottom_card.pack(fill=tk.X)

        # Left: Total Portfolio Investment label
        total_box = tk.Frame(bottom_card, bg=self.BG_CARD)
        total_box.pack(side=tk.LEFT)

        tk.Label(
            total_box,
            text="Total Portfolio Investment:",
            font=("Segoe UI", 11, "bold"),
            fg=self.TEXT_MUTED,
            bg=self.BG_CARD,
        ).pack(side=tk.LEFT, padx=(0, 10))

        tk.Label(
            total_box,
            textvariable=self.footer_total_var,
            font=("Segoe UI", 18, "bold"),
            fg=self.TEXT_CYAN,
            bg=self.BG_CARD,
        ).pack(side=tk.LEFT)

        # Right: Action buttons
        actions_box = tk.Frame(bottom_card, bg=self.BG_CARD)
        actions_box.pack(side=tk.RIGHT)

        self.clear_btn = tk.Button(
            actions_box,
            text="CLEAR PORTFOLIO",
            command=self.handle_clear_portfolio,
            font=("Segoe UI", 10, "bold"),
            bg=self.DANGER_RED,
            fg=self.TEXT_WHITE,
            activebackground=self.DANGER_RED_HOVER,
            activeforeground=self.TEXT_WHITE,
            relief=tk.FLAT,
            cursor="hand2",
            padx=16,
            pady=8,
        )
        self.clear_btn.pack(side=tk.RIGHT, padx=(10, 0))

        self.save_btn = tk.Button(
            actions_box,
            text="SAVE PORTFOLIO",
            command=self.handle_save_portfolio,
            font=("Segoe UI", 10, "bold"),
            bg=self.ACCENT_TEAL,
            fg=self.TEXT_WHITE,
            activebackground=self.ACCENT_TEAL_HOVER,
            activeforeground=self.TEXT_WHITE,
            relief=tk.FLAT,
            cursor="hand2",
            padx=18,
            pady=8,
        )
        self.save_btn.pack(side=tk.RIGHT)

    
    def handle_add_stock(self):
        """Validate user inputs, add/update stock in portfolio, and refresh UI."""
        raw_symbol = self.symbol_var.get()
        raw_quantity = self.quantity_var.get()

        is_valid, result = validate_stock_input(raw_symbol, raw_quantity)
        if not is_valid:
            self.status_var.set(result.replace("\n", " "))
            messagebox.showerror("Invalid Input", result)
            return

        symbol, quantity = result
        action = add_or_update_stock(self.portfolio, symbol, quantity)

        # Clear input fields and focus back to symbol entry for fast entry
        self.symbol_var.set("")
        self.quantity_var.set("")
        self.symbol_entry.focus_set()

        if action == "added":
            self.status_var.set(f"Added {quantity} shares of {symbol} to portfolio.")
        else:
            self.status_var.set(f"Updated {symbol} by adding {quantity} more shares.")

        self._refresh_dashboard()

    def handle_remove_stock(self, symbol):
        """Remove the chosen stock from the portfolio and recalculate totals."""
        if remove_stock(self.portfolio, symbol):
            self.status_var.set(f"Removed {symbol} from portfolio.")
            self._refresh_dashboard()

    def handle_clear_portfolio(self):
        """Clear all entries from the portfolio after user confirmation."""
        if not self.portfolio:
            messagebox.showinfo("Empty Portfolio", "Your portfolio is already empty.")
            return

        confirm = messagebox.askyesno(
            "Confirm Clear",
            "Are you sure you want to remove all stocks from your portfolio?",
        )
        if confirm:
            self.portfolio.clear()
            self.status_var.set("Portfolio cleared.")
            self._refresh_dashboard()

    def handle_save_portfolio(self):
        """Export the portfolio to portfolio.csv and notify the user."""
        success, message = save_portfolio_to_csv(self.portfolio)
        if success:
            self.status_var.set("Portfolio successfully saved to portfolio.csv.")
            messagebox.showinfo("Portfolio Saved", message)
        else:
            self.status_var.set(message)
            messagebox.showwarning("Cannot Save Portfolio", message)

    def _refresh_dashboard(self):
        """Update summary cards, footer total, and re-render portfolio table rows."""
        summary = calculate_portfolio_summary(self.portfolio)
        formatted_total = f"${summary['total_investment']:,}"

        self.total_investment_var.set(formatted_total)
        self.num_stocks_var.set(str(summary["num_stocks"]))
        self.total_quantity_var.set(str(summary["total_quantity"]))
        self.footer_total_var.set(formatted_total)

        # Clear existing row widgets
        for widget in self.rows_frame.winfo_children():
            widget.destroy()

        if not self.portfolio:
            empty_label = tk.Label(
                self.rows_frame,
                text="No stocks in your portfolio yet. Enter a symbol and quantity above.",
                font=("Segoe UI", 10, "italic"),
                fg=self.TEXT_MUTED,
                bg=self.BG_CARD,
                pady=36,
            )
            empty_label.pack(fill=tk.X)
            return

        # Render each stock entry row
        for row_idx, item in enumerate(self.portfolio):
            row_bg = self.BG_CARD if row_idx % 2 == 0 else self.BG_ROW_ALT
            row_frame = tk.Frame(self.rows_frame, bg=row_bg, pady=8, padx=8)
            row_frame.pack(fill=tk.X)
            self._configure_table_columns(row_frame)

            tk.Label(
                row_frame,
                text=item["symbol"],
                font=("Segoe UI", 10, "bold"),
                fg=self.TEXT_WHITE,
                bg=row_bg,
                anchor="w",
            ).grid(row=0, column=0, sticky="ew", padx=8)

            tk.Label(
                row_frame,
                text=f"${item['price']:,}",
                font=("Segoe UI", 10),
                fg=self.TEXT_WHITE,
                bg=row_bg,
                anchor="e",
            ).grid(row=0, column=1, sticky="ew", padx=8)

            tk.Label(
                row_frame,
                text=str(item["quantity"]),
                font=("Segoe UI", 10),
                fg=self.TEXT_WHITE,
                bg=row_bg,
                anchor="e",
            ).grid(row=0, column=2, sticky="ew", padx=8)

            tk.Label(
                row_frame,
                text=f"${item['investment']:,}",
                font=("Segoe UI", 10, "bold"),
                fg=self.TEXT_CYAN,
                bg=row_bg,
                anchor="e",
            ).grid(row=0, column=3, sticky="ew", padx=8)

            action_cell = tk.Frame(row_frame, bg=row_bg)
            action_cell.grid(row=0, column=4, sticky="ew", padx=8)

            remove_btn = tk.Button(
                action_cell,
                text="Remove",
                command=lambda sym=item["symbol"]: self.handle_remove_stock(sym),
                font=("Segoe UI", 9, "bold"),
                bg=self.DANGER_RED,
                fg=self.TEXT_WHITE,
                activebackground=self.DANGER_RED_HOVER,
                activeforeground=self.TEXT_WHITE,
                relief=tk.FLAT,
                cursor="hand2",
                padx=12,
                pady=3,
            )
            remove_btn.pack()


def main():
    """Application entry point."""
    root = tk.Tk()
    StockPortfolioApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
