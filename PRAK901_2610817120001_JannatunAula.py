initial_items = input().split(", ")

new_item = input()
item_bought = input()

initial_items.append(new_item)

if item_bought in initial_items:
    initial_items.remove(item_bought)
else:
    print(item_bought, "tidak ada di daftar")

print("Daftar belanja :", initial_items)
print("Jumlah barang :", len(initial_items))