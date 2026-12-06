import csv


def stock_portfolio_tracker():
    stock_prices = {
        "AAPL": 180.0,
        "TSLA": 250.0,
        "GOOGL": 140.0,
        "MSFT": 420.0,
        "AMZN": 185.0,
    }

    portfolio = []
    total_investment = 0.0

    print("Available Stocks & Current Prices:")
    for stock, price in stock_prices.items():
        print(f" - {stock}: ₹{price}")
    print("\nEnter your stock holdings (type 'done' when finished):")

    while True:
        ticker = input("\nEnter Stock Symbol (e.g., AAPL): ").upper().strip()
        if ticker == "DONE":
            break

        if ticker not in stock_prices:
            print("Stock not found in our list. Please choose from the available stocks.")
            continue

        try:
            quantity = int(input(f"Enter quantity for {ticker}: "))
            if quantity <= 0:
                print("Quantity must be greater than 0.")
                continue
        except ValueError:
            print("Please enter a valid whole number for quantity.")
            continue

        price = stock_prices[ticker]
        value = price * quantity
        total_investment += value

        portfolio.append({
            "Stock": ticker,
            "Quantity": quantity,
            "Price": price,
            "Total Value": value,
        })
        print(f"Added {quantity} shares of {ticker} (Value: ₹{value:.2f})")

    if not portfolio:
        print("\nNo stocks were added to your portfolio.")
        return

    print("\n--- Portfolio Summary ---")
    for item in portfolio:
        print(f"{item['Stock']} | Qty: {item['Quantity']} | Price: ₹{item['Price']:.2f} | Subtotal: ₹{item['Total Value']:.2f}")
    print(f"Total Investment Value: ₹{total_investment:.2f}")

    save_choice = input("\nDo you want to save this report to a CSV file? (yes/no): ").lower().strip()
    if save_choice == "yes":
        filename = "portfolio_summary.csv"
        with open(filename, mode="w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["Stock", "Quantity", "Price", "Total Value"])
            writer.writeheader()
            writer.writerows(portfolio)
            writer.writerow({"Stock": "TOTAL", "Quantity": "", "Price": "", "Total Value": total_investment})
        print(f"Report saved successfully to {filename}!")


if __name__ == "__main__":
    stock_portfolio_tracker()