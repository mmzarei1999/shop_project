import shop_utils
import validation
products = []
total = 0
customer_name = input("please enter customer name : Mr./Mrs. ")
while True:
    product_name = input("enter your prouducts :(press 1 for exit) ")
    if product_name == "1":
        break
    while True:
        price = float(input("enter your products price : "))
        if validation.valid_price(price):
            break
        print("price can not be zero or lower! ")
    while True:
        qty = int(input("enter how many you want : "))
        if validation.valid_qty(qty):
            break
        print("number of products can not be zero or lower!")
    total_sell = shop_utils.total_calculate(price, qty)
    product = {
        "product_name": product_name,
        "price": price,
        "number of products": qty,
        "total": total_sell
    }
    products.append(product)

    total += total_sell
    discount = shop_utils.calculate_discount(total)
    price_after_discount = total - discount
    tax = shop_utils.calculate_tax(price_after_discount)
    finall_price = shop_utils.calculate_final_price(total, discount, tax)


print("\n ============wellcome===============")
print(f"costomer name :{customer_name}")
print("======================================")
for product in products:
    print(f"product_name :{product["product_name"]}")
    print(f"fee price :{product["price"]}")
    print(f"number of products :{product["number of products"]}")
    print(f"total price :{product["total"]}")
print("======================================")
print("total sell :", total)
print("discount :", discount)
print("tax :",tax)
print("======================================")
print("finall price :", finall_price)