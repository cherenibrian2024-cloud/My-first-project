# Njere Khata - Version 2
# Now saves all sales and shows daily total

print("Welcome to Njere Khata - Version 2")
print("Type 'done' when you finish for the day")
print("-------------------------------------")

total_sales = 0
total_profit = 0
sales_list = []

while True:
    item = input("\nWhat did you sell? (or type done): ")
    if item.lower() == "done":
        break
    
    amount = float(input("Sold for? $"))
    cost = float(input("Cost was? $"))
    
    profit = amount - cost
    total_sales += amount
    total_profit += profit
    sales_list.append(f"{item} - Sold ${amount}, Profit ${profit}")

    print(f"Saved! Profit on this: ${profit}")

print("\n========== DAILY REPORT ==========")
for sale in sales_list:
    print(sale)

print("-------------------------------------")
print(f"Total Sales Today: ${total_sales}")
print(f"Total Profit Today: ${total_profit}")

if total_profit > 0:
    print("Makorokoto! Good business today!")
else:
    print("Today was tough, tomorrow will be better.")

# Save to file
with open("today_sales.txt", "w") as file:
    file.write("NJERE KHATA - DAILY REPORT\n")
    for sale in sales_list:
        file.write(sale + "\n")
    file.write(f"\nTotal Sales: ${total_sales}\n")
    file.write(f"Total Profit: ${total_profit}\n")

print("\nReport saved to today_sales.txt")
