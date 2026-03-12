from collections import deque
class StockAnalyzer:

    def __init__(self):
        self.prices = []

    def add_price(self, price):
        self.prices.append(price)
        print("Price added")

    def next_greater_price(self):

        prices = self.prices
        result = [-1] * len(prices)
        stack = []

        for i in range(len(prices)):

            while stack and prices[i] > prices[stack[-1]]:
                index = stack.pop()
                result[index] = prices[i]

            stack.append(i)

        print("\nNext Greater Prices:")

        for i in range(len(prices)):
            print(prices[i], "->", result[i])

    def max_profit(self):

        if len(self.prices) < 2:
            print("Not enough data")
            return

        min_price = self.prices[0]
        max_profit = 0

        for price in self.prices:

            if price < min_price:
                min_price = price

            profit = price - min_price

            if profit > max_profit:
                max_profit = profit

        print("Maximum Profit:", max_profit)

    def moving_average(self, window):

        if len(self.prices) < window:
            print("Not enough data")
            return

        print("\nMoving Averages:")

        for i in range(len(self.prices) - window + 1):

            avg = sum(self.prices[i:i+window]) / window
            print("Window", self.prices[i:i+window], "->", round(avg,2))

analyzer = StockAnalyzer()

while True:

    print("\n1. Add Stock Price (Stream)")
    print("2. Next Greater Price")
    print("3. Maximum Profit")
    print("4. Moving Average")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        price = float(input("Enter stock price: "))
        analyzer.add_price(price)

    elif choice == "2":

        analyzer.next_greater_price()

    elif choice == "3":

        analyzer.max_profit()

    elif choice == "4":

        window = int(input("Enter window size: "))
        analyzer.moving_average(window)

    elif choice == "5":
        print("Program exited")
        break

    else:
        print("Invalid choice")