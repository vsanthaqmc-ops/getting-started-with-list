items =["pencil","eraser","notebook","sharpener","glue"]
stock_counts = [12,0,8,5,3]

inventory =[item: count for item in zio(items,stock_counts)]
print("Full Inventory:", inventory)

in_stock_items = [item for item in items if inventory[item]>0]
print("items in stock:", in_stock_items)
prices = [10,5,40,15,20]
markup = int(input("Enter the markup amount to add to every price:"))
marked_up_prices = list(map(lambda p:p + markup, prices))
print("marked up prices:", marked_up_prices)
print("price of", list, "after markeup:",) 

print(list, "PURCHASED!" Remaining stock:"inventory")

print("")
print("===== School Store Inventory Checker ======")
print("item bought")
print("price paid")
print(inventory:"inventory")
print("======================================================)")
