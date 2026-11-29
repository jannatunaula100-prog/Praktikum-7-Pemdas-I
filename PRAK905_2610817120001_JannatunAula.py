n = int(input())

stock = {}

for i in range(n):
    data = input().split()
    stock[data[0]] = int(data[1])

m = int(input())

for i in range(m):
    data = input().split()
    item = data[0]
    quantity = int(data[1])

    if item not in stock:
        print("Barang", item, "tidak ada")
    elif stock[item] < quantity:
        print("Stok", item, "tidak cukup")
    else:
        stock[item] = stock[item] - quantity
        print("Terjual", item, str(quantity) + ", sisa", stock[item])

print("Stok akhir :", stock)