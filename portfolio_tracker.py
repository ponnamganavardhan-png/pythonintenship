# 1. Hardcoded dictionary defining stock prices
stock_prices = {
    "AAPL": 180,  # Apple
    "TSLA": 250,  # Tesla
    "GOOG": 175,  # Google
    "MSFT": 420,  # Microsoft
    "AMZN": 185   # Amazon
}

print("--- Welcome to the Stock Portfolio Tracker ---")
print("Available stocks to track:", list(stock_prices.keys()))
print("-" * 45)

# 2. Get User Input
stock_name = input("Enter the stock symbol you own (e.g., AAPL): ").upper().strip()

# Check if the stock exists in our dictionary
if stock_name in stock_prices:
    try:
        quantity = int(input(f"How many shares of {stock_name} do you own? "))
        
        if quantity < 0:
            print("Quantity cannot be negative!")
        else:
            # 3. Calculate the investment value
            price_per_share = stock_prices[stock_name]
            total_value = quantity * price_per_share
            
            # Display results to the user
            print("\n--- Portfolio Summary ---")
            print(f"Stock: {stock_name}")
            print(f"Price per share: ${price_per_share}")
            print(f"Quantity: {quantity}")
            print(f"Total Investment Value: ${total_value}")
            print("-" * 25)
            
            # 4. File Handling: Save the result to a .txt file
            filename = "portfolio_summary.txt"
            with open(filename, "w") as file:
                file.write("--- STOCK PORTFOLIO REPORT ---\n")
                file.write(f"Stock Symbol: {stock_name}\n")
                file.write(f"Price Per Share: ${price_per_share}\n")
                file.write(f"Shares Owned: {quantity}\n")
                file.write(f"Total Portfolio Value: ${total_value}\n")
            
            print(f"\nSuccess! Your portfolio summary has been saved to '{filename}'.")
            
    except ValueError:
        print("Invalid input! Please enter a whole number for the quantity.")
else:
    print(f"Error: '{stock_name}' is not in our system. Please try again with a valid symbol.")