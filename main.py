#asg2 VARIANT A
#Shop Receipt Program

#task1
customer_name = input("Enter customer name: ")
total = 0.0
count = 0
while True:
    product = input("Enter product name (or 'done' to finish): ")

    if product.lower() == 'done':
        break

    price = float(input("Enter price: "))
    total += price
    count += 1

print("\nCustomer:", customer_name.upper())
print("Items:", count)
print("Subtotal:", total, "KZT")

#task2
if total < 3000:
    discount_rate = 0
    discount_label = "No discount"
elif total < 7000:
    discount_rate = 0.05
    discount_label = "5% discount"
else:
    discount_rate = 0.15
    discount_label = "15% discount"

discount_amount = total * discount_rate
final_total = total - discount_amount

print("\n-----------------------------")
print("Discount tier:", discount_label)
print("Discount:", discount_amount, "KZT")
print("Total:", final_total, "KZT")


#task3
print("\nName (uppercase):", customer_name.upper())
print("Name (lowercase):", customer_name.lower())
