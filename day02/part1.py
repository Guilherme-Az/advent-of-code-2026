with open("input.txt", "r", encoding = "utf-8") as file:
    data = file.read().strip()

color_values = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
distance = 0
origin = color_values["r"]

for char in range(len(data)):
    destination = color_values[data[char]]
    if destination > origin:
        distance += destination - origin
    else:
        distance += 6 - origin + destination

    origin = destination

print(distance)