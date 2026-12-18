print("Welcome to Njere Khata_Smart Ledger")

name=input("Trader name:")
item=input("What did you sell ?")
amount=float(input("How much? $"))
cost=float(input("What was your cost? $"))

profit=amount -cost
print("\n........Receipt........")
print("Trader : {name}")
print("Item:{item}")
print("Sold for:${amount}")
print("Profit:${profit}")
if profit>0:
    print("Good business!Makorokoto!") 
else:
    print("Loss today,try again tomorrow.")
