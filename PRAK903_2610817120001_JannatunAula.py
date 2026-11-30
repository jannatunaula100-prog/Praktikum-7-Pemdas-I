n = int(input())

city_list = []

for i in range(n):
    data = input().split()
    name = data[0]
    latitude = float(data[1])
    longitude = float(data[2])

    city = (name, latitude, longitude)
    city_list.append(city)

for city in city_list:
    print(city[0], " : lintang ", city[1], ", bujur ", city[2], sep="")

print("Tujuan pertama :", city_list[0])