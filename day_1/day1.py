from collections import Counter

#-------------------part 1------------------
with open("day_1\\input.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

clean_lines = [line.strip() for line in lines]
clean_lines = [int(line) for line in clean_lines]

counts = Counter(clean_lines)

print("Most common values:", counts.most_common(3))
print("Multiplied:", counts.most_common(3)[0][0] * counts.most_common(3)[1][0] * counts.most_common(3)[2][0])

#-------------------part 2------------------
print("Least common values:", counts.most_common()[-4:-1])
print("Multiplied:", counts.most_common()[-3][0] * counts.most_common()[-2][0] * counts.most_common()[-1][0])