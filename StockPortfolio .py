stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 400,
    "AMZN": 200
}

total = 0

print("Welcome to Stock Portfolio Tracker!")
print("\nAvailable Stocks:")

for name, price in stocks.items():
    print(name, ":", price)

while True:
    name = input("\nEnter stock name: ").upper()

    if name not in stocks:
        print("Stock not available!")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Enter a positive quantity!")
        continue

    investment = stocks[name] * quantity
    total += investment

    print("Investment:", investment)

    choice = input("Add another stock? (yes/no): ").lower()

    if choice != "yes":
        break

print("\nTotal Investment:", total)
print("Thank you!")