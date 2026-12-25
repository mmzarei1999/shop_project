def total_calculate(price, qty):
    total = price * qty
    return total
def calculate_discount(total):
    if total < 500000 :
        discount = total * 0
    elif total < 1000000 :
        discount = total * (5 / 100)
    elif total < 2000000 :
        discount = total * (10 / 100)
    else:
        discount = total * (15 / 100)
    return discount
def calculate_tax(price_after_discount):
    tax = price_after_discount * (10 / 100)
    return tax
def calculate_final_price(total, discount, tax):
    final_price = total - discount + tax
    return final_price