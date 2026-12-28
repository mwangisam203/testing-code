"""Topic 31: practical patterns with lists of dictionaries."""


products = [
    {"name": "notebook", "category": "school", "price": 4.50},
    {"name": "backpack", "category": "school", "price": 35.00},
    {"name": "coffee", "category": "food", "price": 3.25},
    {"name": "sandwich", "category": "food", "price": 8.75},
]


# Pattern 1: filter items.
# Question: Which products cost less than $10?
cheap_products = []
for product in products:
    if product["price"] < 10:
        cheap_products.append(product)

print("Cheap products:")
for product in cheap_products:
    print(f"- {product['name']}")


# Pattern 2: search for one item.
# Question: Where is the backpack?
found_product = None
for product in products:
    if product["name"] == "backpack":
        found_product = product
        break

print(f"Found: {found_product}")


# Pattern 3: group by a key.
# Question: Which products belong to each category?
products_by_category = {}
for product in products:
    category = product["category"]

    if category not in products_by_category:
        products_by_category[category] = []

    products_by_category[category].append(product["name"])

print(products_by_category)


# Tip: `any` answers "Does at least one item match?"
has_expensive_product = any(product["price"] > 30 for product in products)
print(f"Any expensive product? {has_expensive_product}")

# This list-of-dictionaries shape appears constantly in real Python:
# API results, database rows, CSV files, reports, and user records.

all_have_prices = all("price" in product for product in products)
print(f"Every product has a price? {all_have_prices}")

cheapest_product = min(products, key=lambda product: product["price"])
print(f"Cheapest product: {cheapest_product['name']}")

def products_in_category(items, category):
    return [product for product in items if product["category"] == category]

print(f"Food products: {products_in_category(products, 'food')}")

small_orders = [{'total': 8}, {'total': 13}]
order_total = sum(order['total'] for order in small_orders)
print(f'Combined order total: ${order_total}')

small_roster = [{'name': 'Lee', 'score': 80}, {'name': 'Ari', 'score': 80}]
roster_order = sorted(small_roster, key=lambda row: (-row['score'], row['name']))
print(f'Roster tie broken by name: {roster_order}')
