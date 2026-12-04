with open("input.txt", "r", encoding = "utf-8") as file:
    barcode = "".join(line.strip() for line in file)

    known_indexes = []
    colors = []

for index in range(len(barcode)):
    if barcode[index] != "?":
        known_indexes.append(index)
        if barcode[index] not in colors:
            colors.append(barcode[index])

min_size_pattern = len(colors)

while True:
    finished = True
    pattern_colors = {}
    for index in known_indexes:
        if index % min_size_pattern not in pattern_colors:
            pattern_colors[index % min_size_pattern] = barcode[index]

        elif pattern_colors[index % min_size_pattern] != barcode[index]:
                finished = False
                break

    if finished:
        break

    min_size_pattern += 1

print(min_size_pattern)