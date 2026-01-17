stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 130
}

total_investment = 0

print("📈 Welcome to Stock Portfolio Tracker")
print("------------------------------------")
print("Available Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ₹{price}")

num_stocks = int(input("\nEnter number of different stocks you want to buy: "))

for i in range(num_stocks):
    print(f"\nStock {i + 1}")
    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        stock_price = stock_prices[stock_name]
        investment = stock_price * quantity
        total_investment += investment
        print(f"Investment for {stock_name}: ₹{investment}")
    else:
        print("❌ Stock not available.")

print("\n------------------------------------")
print(f"💰 Total Portfolio Investment: ₹{total_investment}")
print("------------------------------------")

# ✅ FIXED FILE HANDLING (UTF-8)
with open("portfolio.txt", "w", encoding="utf-8") as file:
    file.write("Stock Portfolio Tracker Report\n")
    file.write("--------------------------------\n")
    file.write(f"Total Portfolio Investment: ₹{total_investment}\n")

print("📁 Investment details saved to portfolio.txt")
