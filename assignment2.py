### Q2 on Software Purchase ###

sales_price = 100 # this is the retail price of the software
quantity_discount = [10, 20, 50, 100] # quantity thresholds for discounts

discount_rates = [0.20, 0.30, 0.40, 0.50] # these are the corresponding discount rates on the product 

def calculate_disocunted_price(sales_price, quantity):

    if quantity >= quantity_discount[3]:
        discount = discount_rates[3]
    elif quantity >= quantity_discount[2]:
        discount = discount_rates[2]
    elif quantity >= quantity_discount[1]:
        discount = discount_rates[1]
    elif quantity >= quantity_discount[0]:
        discount = discount_rates[0]
    else:
        discount = 0.0

    discounted_price = sales_price * (1 - discount)
    total_price = discounted_price * quantity

    return discounted_price, total_price, discount

quantity = int(input("Enter the number of software packages to purchase: "))
discounted_price, total_price, discount = calculate_disocunted_price(sales_price, quantity)

print("* " * 10)
print(f"For purchasing {quantity} software packages,")
print(f"The discount applied is {discount*100} %")
print(f"The discounted price per package is Nle{discounted_price:.2f}")
print(f"The total price after discount is Nle{total_price:.2f}")
print("* " * 10)