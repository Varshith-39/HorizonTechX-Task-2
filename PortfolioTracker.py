stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 320,
    "AMZN": 140
}

total_investment = 0

print("===== Stock Portfolio Tracker =====")
print("Available Stocks:")

for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

num_stocks = int(input("\nHow many different stocks do you own? "))

portfolio = {}

for i in range(num_stocks):
    stock_name = input("\nEnter Stock Name: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter Quantity: "))
        portfolio[stock_name] = quantity

        investment = stock_prices[stock_name] * quantity
        total_investment += investment
    else:
        print("Stock not available!")

print("\n===== Portfolio Summary =====")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity

    print(f"{stock} - Quantity: {quantity}, Price: ${price}, Total: ${investment}")

print("\nTotal Investment Value = $", total_investment)

with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("----------------------------\n")

    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        investment = price * quantity

        file.write(f"{stock} - Quantity: {quantity}, Price: ${price}, Total: ${investment}\n")

    file.write(f"\nTotal Investment Value = ${total_investment}")

print("\nPortfolio saved to portfolio.txt")