with open("input.txt", "r", encoding = "utf-8") as file:
    data = file.read().strip()

color_values = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
colors_left = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
distance = 0

for char in data:
    colors_left[char] += 1

for color in color_values:
    if colors_left[color] == 0:
        colors_left.pop(color)

origin = "r"

while colors_left:
    color_distance = {}
    for color in colors_left:
        if color_values[color] > color_values[origin]:
            color_distance[color] = color_values[color] - color_values[origin]
        else:
            color_distance[color] = 6 - color_values[origin] + color_values[color]

    destination = max(color_distance, key = color_distance.get)
    distance += color_distance[destination]
    colors_left[destination] -= 1
    if (colors_left[destination] == 0):
        colors_left.pop(destination)
    origin = destination

print(distance)