n = int(input())

stock = {}

for i in range(n):
    data = input().split()
    product_name = data[0]
    quantity = int(data[1])
    stock[product_name] = quantity

search = input()

for item in stock:
    print(item, ":", stock[item])

if search in stock:
    print("Stok", search, "saat ini :", stock[search])
else:
    print("Barang", search, "tidak ada di gudang")