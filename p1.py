def get_prices(count):
    prices = []

    for i in range(count):
        price = int(input("Enter the price: "))
        prices.append(price)

    return prices


def calculate_results(prices):
    total = 0
    expensive = prices[0]
    least = prices[0]
    above_1000 = 0

    for price in prices:
        total += price

        if price > expensive:
            expensive = price

        if price < least:
            least = price

        if price >= 1000:
            above_1000 += 1

    average = total / len(prices)

    return total, average, expensive, least, above_1000


def show_results(total, average, expensive, least, above_1000):
    print("Total Cart value:", total)
    print("Average:", average)
    print("Expensive product:", expensive)
    print("Least product:", least)
    print("More than 1k:", above_1000)


count = int(input("Enter the no of products: "))

prices = get_prices(count)
total, average, expensive, least, above_1000 = calculate_results(prices)
show_results(total, average, expensive, least, above_1000)