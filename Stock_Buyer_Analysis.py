import math

class Stock:
    def __init__(self, name, sector, price, eps, pe_ratio, growth_rate, weight):
        self.name = name
        self.sector = sector
        self.price = price
        self.eps = eps
        self.pe_ratio = pe_ratio
        self.growth_rate = growth_rate / 100  # convert to decimal
        self.weight = weight / 100  # percentage of portfolio
        self.discount_rate = 0.10  # assumed 10% for now
        self.intrinsic_value = self.calculate_intrinsic_value()

    def calculate_intrinsic_value(self, years=5, terminal_growth_rate=0.02):
        future_cash_flows = 0
        for year in range(1, years + 1):
            future_eps = self.eps * ((1 + self.growth_rate) ** year)
            discounted_eps = future_eps / ((1 + self.discount_rate) ** year)
            future_cash_flows += discounted_eps

        terminal_value = (self.eps * ((1 + self.growth_rate) ** years)) * (1 + terminal_growth_rate) / (self.discount_rate - terminal_growth_rate)
        discounted_terminal_value = terminal_value / ((1 + self.discount_rate) ** years)
        
        return future_cash_flows + discounted_terminal_value

    def valuation_status(self):
        if self.price < self.intrinsic_value * 0.9:
            return "Undervalued"
        elif self.price > self.intrinsic_value * 1.1:
            return "Overvalued"
        else:
            return "Fairly Valued"

class Portfolio:
    def __init__(self):
        self.stocks = []

    def add_stock(self, stock: Stock):
        self.stocks.append(stock)

    def evaluate_portfolio(self):
        print("\n--- Portfolio Evaluation ---")
        total_weight = sum([s.weight for s in self.stocks])
        if abs(total_weight - 1.0) > 0.01:
            print("⚠️ Portfolio weights do not add up to 100%. Please rebalance.")
            return
        
        sector_allocation = {}
        for stock in self.stocks:
            sector_allocation[stock.sector] = sector_allocation.get(stock.sector, 0) + stock.weight

        print("\nStock Reports:")
        for stock in self.stocks:
            print(f"- {stock.name} ({stock.sector})")
            print(f"  Price: ${stock.price:.2f} | EPS: ${stock.eps:.2f} | P/E: {stock.pe_ratio}")
            print(f"  Intrinsic Value: ${stock.intrinsic_value:.2f} | Valuation: {stock.valuation_status()}")
            print(f"  Portfolio Weight: {stock.weight * 100:.1f}%\n")

        print("Sector Allocation:")
        for sector, weight in sector_allocation.items():
            print(f"  {sector}: {weight * 100:.1f}%")
        
        if max(sector_allocation.values()) > 0.5:
            print("⚠️ Overconcentration in one sector. Consider rebalancing for better diversification.")
        else:
            print("✅ Portfolio appears reasonably diversified.")

# --------------------
# Example Usage
# --------------------
if __name__ == "__main__":
    portfolio = Portfolio()

    print("Enter your portfolio stocks (up to 5 for demo):")
    for _ in range(5):
        add = input("\nAdd another stock? (y/n): ").strip().lower()
        if add != 'y':
            break

        name = input("Stock Name: ")
        sector = input("Sector: ")
        price = float(input("Current Price ($): "))
        eps = float(input("EPS: "))
        pe_ratio = float(input("P/E Ratio: "))
        growth_rate = float(input("Expected EPS Growth Rate (%): "))
        weight = float(input("Portfolio Weight (% of total): "))

        stock = Stock(name, sector, price, eps, pe_ratio, growth_rate, weight)
        portfolio.add_stock(stock)

    portfolio.evaluate_portfolio()
