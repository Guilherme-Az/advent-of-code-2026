with open("input.txt", "r", encoding = "utf-8") as file:
    data = file.read().strip()

color_values = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
distance = 0
origin = color_values["r"]

for i in range(len(data)):
    destination = color_values[data[i]]
    if destination > origin:
        distance += destination - origin
    else:
        distance += 6 - origin + destination

    origin = color_values[data[i]]

print(distance)