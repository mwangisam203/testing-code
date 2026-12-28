"""Topic 39: map, filter, and reduce-style thinking."""


from functools import reduce


prices = [10, 25, 7]

# `map` transforms every item.
# Think: same number of items, different shape/value.
prices_with_tax = list(map(lambda price: price * 1.06, prices))
print(prices_with_tax)


# `filter` keeps only some items.
# Think: maybe fewer items, same original values.
expensive_prices = list(filter(lambda price: price >= 10, prices))
print(expensive_prices)


# `reduce` combines many items into one result.
# Think: list goes in, one final value comes out.
total = reduce(lambda running_total, price: running_total + price, prices, 0)
print(total)


# Example 2: the same transformations using comprehensions and `sum`.
# This is often easier to read in everyday Python.
prices_with_tax_clear = [price * 1.06 for price in prices]
expensive_prices_clear = [price for price in prices if price >= 10]
total_clear = sum(prices)

print(prices_with_tax_clear)
print(expensive_prices_clear)
print(total_clear)


# Example 3: reduce can also keep the "best so far".
# Here the running value is the highest price we have seen.
highest_price = reduce(
    lambda highest, price: price if price > highest else highest,
    prices,
    prices[0],
)
print(f"Highest price: {highest_price}")

# Python often has clearer alternatives:
# - list comprehensions instead of map/filter
# - sum(prices) instead of reduce for adding
# Learn these so you can read them, then choose the clearest option.

small_prices = list(filter(lambda price: price < 10, prices))
print(f"Prices under ten: {small_prices}")

average_price = sum(prices) / len(prices)
print(f"Average price: {average_price:.2f}")

lowest_price = min(prices)
print(f"Lowest price: {lowest_price:.2f}")

price_count = len(small_prices)
print(f"Number of prices under ten: {price_count}")

print(f"Total of small prices: {sum(small_prices):.2f}")

has_price_over_twenty = any(price > 20 for price in prices)
print(f"Any price over twenty? {has_price_over_twenty}")

has_expensive_item = any(price > 15 for price in prices)
print(f"Any item over fifteen? {has_expensive_item}")

discounted_prices = [round(price * 0.9, 2) for price in prices]
print(f"Prices after ten percent off: {discounted_prices}")

largest_small_price = max(small_prices) if small_prices else 0
print(f"Largest price under ten: {largest_small_price:.2f}")

taxed_price_total = sum(prices_with_tax_clear)
print(f"Total with tax: {taxed_price_total:.2f}")

def discount_prices(values, rate):
    return [round(value * (1 - rate), 2) for value in values]

print(f"Prices after discount: {discount_prices(prices, 0.1)}")

discounted_price_total = sum(discount_prices(prices, 0.05))
print(f"Total after five percent off: {discounted_price_total:.2f}")

quantities = [0, 2, 4]
print(f'Any item in stock? {any(quantity > 0 for quantity in quantities)}')

quiz_scores = [76, 84, 91]
print(f'Every quiz passed? {all(score >= 70 for score in quiz_scores)}')

text_scores = ['72', '88', '95']
score_values = list(map(int, text_scores))
print(f'Converted scores: {score_values}')
