prices = [450, 1200, 300, 980, 75]
highest_price=prices[0]
lowest_price=prices[0]
for price in prices:
    if price > highest_price:
        highest_price=price
    if price < lowest_price:
        lowest_price= price 
print(highest_price)
print(lowest_price)