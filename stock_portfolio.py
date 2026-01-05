class StockPortfolio:
    def __init__(self, stock_prices):
        self.stock_prices = stock_prices
        self.portfolio = {}
    
    
    def buy_stock(self, stock, qty, price=None):
        if stock not in self.stock_prices:
            
            if price is None:
                print("Enter a valid price for the new stock!")
                return
            self.stock_prices[stock] = price
        elif price is not None:
            
            self.stock_prices[stock] = price

        if stock in self.portfolio:
            self.portfolio[stock] += qty
        else:
            self.portfolio[stock] = qty
        print(f"Bought {qty} shares of {stock} at ${self.stock_prices[stock]} each.")


    def sell_stock(self, stock, qty):
        if stock not in self.portfolio:
            print(f"No {stock} in portfolio to sell.")
            return
        if qty >= self.portfolio[stock]:
            del self.portfolio[stock]
            print(f"Sold all shares of {stock}.")
        else:
            self.portfolio[stock] -= qty
            print(f"Sold {qty} shares of {stock}.")

    def update_price(self, stock, new_price):
        if stock in self.stock_prices:
            self.stock_prices[stock] = new_price
            print(f"{stock} price updated to ${new_price}.")
        else:
            print("Stock not found.")

    def portfolio_value(self):
        return sum(qty * self.stock_prices[stk] for stk, qty in self.portfolio.items())
    
    def show_portfolio(self, sort_by='name'):
        if not self.portfolio:
            print("Portfolio is empty.")
            return
        
        items = list(self.portfolio.items())
        if sort_by == 'value':
            items.sort(key=lambda x: x[1] * self.stock_prices[x[0]], reverse=True)
        else:
            items.sort()
        
        print("\nPortfolio Summary")
        print("="*40)
        print(f"{'Stock':<10}{'Qty':<10}{'Price':<10}{'Value':<10}")
        print("-"*40)
        for stock, qty in items:
            price = self.stock_prices[stock]
            value = qty * price
            print(f"{stock:<10}{qty:<10}{price:<10}${value:<10,}")
        print("-"*40)
        print(f"TOTAL VALUE: ${self.portfolio_value():,}\n")
    
    def save_portfolio(self, filename="portfolio.txt"):
        with open(filename, "w") as f:
            f.write("Stock Portfolio Summary\n")
            f.write("="*30 + "\n")
            for stock, qty in self.portfolio.items():
                value = qty * self.stock_prices[stock]
                f.write(f"{stock}: {qty} shares = ${value:,}\n")
            f.write(f"TOTAL: ${self.portfolio_value():,}\n")
        print(f"Portfolio saved to {filename}.")


stock_prices = {"APPLE": 180, "TSLA": 250, "GOOGLE": 140, "MSFT": 320}
portfolio = StockPortfolio(stock_prices)

print("Welcome to Advanced Stock Portfolio Tracker!")
print("Available stocks:", list(stock_prices.keys()))

while True:
    print("\nOptions: buy / sell / update / show / save / done")
    action = input("Choose an action: ").lower().strip()
    
    if action == "done":
        break
    elif action == "buy":
        stock = input("Enter stock to buy: ").upper().strip()
        try:
            qty = int(input("Enter quantity to buy: "))
            price_input = input("Enter price per share : ").strip()
            price = float(price_input) if price_input else None
            portfolio.buy_stock(stock, qty, price)
        except ValueError:
            print("Enter a valid number!")
    elif action == "sell":
        stock = input("Enter stock to sell: ").upper().strip()
        try:
            qty = int(input("Enter quantity to sell: "))
            portfolio.sell_stock(stock, qty)
        except ValueError:
            print("Enter a valid number!")
    elif action == "update":
        stock = input("Enter stock to update price: ").upper().strip()
        try:
            price = float(input("Enter new price: "))
            portfolio.update_price(stock, price)
        except ValueError:
            print("Enter a valid price!")
    elif action == "show":
        sort_option = input("Sort by 'name' or 'value'? ").lower().strip()
        portfolio.show_portfolio(sort_by=sort_option)
    elif action == "save":
        filename = input("Enter filename (default: portfolio.txt): ").strip()
        if filename == "":
            filename = "portfolio.txt"
        portfolio.save_portfolio(filename)
    else:
        print("Invalid action!")

print("\nFinal Portfolio:")
portfolio.show_portfolio()
