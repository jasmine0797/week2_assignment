name = input("Enter customer name: ")
is_member = input("Are you a store member? (yes/no): ").lower() == "yes"
total_previous_purchases = float(input("Enter total previous purchases (sum): "))

item1 = input("Enter Item 1 name: ")
price1 = float(input("Enter Item 1 price: "))
qty1 = int(input("Enter Item 1 quantity: "))

item2 = input("Enter Item 2 name: ")
price2 = float(input("Enter Item 2 price: "))
qty2 = int(input("Enter Item 2 quantity: "))

item3 = input("Enter Item 3 name: ")
price3 = float(input("Enter Item 3 price: "))
qty3 = int(input("Enter Item 3 quantity: "))


subtotal = (price1 * qty1) + (price2 * qty2) + (price3 * qty3)
total_items = qty1 + qty2 + qty3

member_discount = is_member * 0.10 * subtotal
bulk_discount = (total_items > 5) * 0.05 * subtotal
loyalty_discount = (total_previous_purchases >= 1000000) * 0.03 * subtotal

total_discount = member_discount + bulk_discount + loyalty_discount
subtotal_after_discounts = subtotal - total_discount

tax = 0.12 * subtotal_after_discounts
shipping = (subtotal <= 500000) * 25000
free_shipping = subtotal > 500000

final_total = subtotal_after_discounts + tax + shipping
total_saved = total_discount + (free_shipping * 25000)

print(f"\n{'='*50}")
print(f"🧾 ELECTRONICS STORE RECEIPT")
print(f"{'='*50}")
print(f"Customer Name   : {name}")
print(f"Member Status   : {is_member}")
print(f"Previous Purch. : {total_previous_purchases:.2f} sum")
print(f"Total Items     : {total_items}")
print("-"*50)
print(f"{'Item':<15}{'Quantity':<10}{'Price':<12}{'Total':<12}")
print("-"*50)
print(f"{item1:<15}{qty1:<10}{price1:<12.2f}{price1 * qty1:<12.2f}")
print(f"{item2:<15}{qty2:<10}{price2:<12.2f}{price2 * qty2:<12.2f}")
print(f"{item3:<15}{qty3:<10}{price3:<12.2f}{price3 * qty3:<12.2f}")
print("-"*50)

print(f"Subtotal before discounts     : {subtotal:,.2f}")
print(f"Member Discount (10%)         : {member_discount:,.2f} | Eligible: {is_member}")
print(f"Bulk Discount (5%)            : {bulk_discount:,.2f} | Eligible: {total_items > 5}")
print(f"Loyalty Discount (3%)         : {loyalty_discount:,.2f} | Eligible: {total_previous_purchases >= 1000000}")
print(f"Total discounts applied       : {total_discount:,.2f}")
print(f"Subtotal after discounts      : {subtotal_after_discounts:,.2f}")
print(f"Tax (12%)                     : {tax:,.2f}")
print(f"Shipping Fee                  : {shipping:,.2f} | Free Shipping: {free_shipping}")
print("-"*50)
print(f"FINAL TOTAL                   : {final_total:,.2f}")
print(f"TOTAL SAVED                   : {total_saved:,.2f}")
print('='*50)