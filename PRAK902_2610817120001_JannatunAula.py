input_scores = input().split()

scores = []
for n in input_scores:
    scores.append(int(n))

scores.sort()

total_scores = 0
for n in scores:
    total_scores = total_scores + n
average = total_scores / len(scores)

print("Nilai urut :", scores)
print("Tertinggi :", max(scores))
print("Terendah :", min(scores))
print("Rata-rata : {:.2f}".format(average))