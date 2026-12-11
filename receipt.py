customer = input("Customer Name : ")
product = input("Product Name : ")
price = float(input("Price : "))
quantity = int(input("Quantity : "))
subtotal = price * quantity
vat = 0.15 * subtotal
total = subtotal + vat 
line = "=" *30
line_2 = "-" * 30
print(line)
print("Receipt")
print(f"Customer : {customer}")
print(line)
print(f"Product : {product}")
print(f"Price : {price:.2f} ETB")
print(f"Quantity : {quantity}")
print(line_2)
print(f" Subtotal : {subtotal:.2f} ETB")
print(f"VAT(15%) : {vat:.2f} ETB")
print(f"Total : {total:.2f} ETB")
print(line)