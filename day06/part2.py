from collections import defaultdict
from collections import deque
import math

def parse(filename):
    connections = defaultdict(list)

    with open(filename, "r", encoding = "utf-8") as file:
        for line in file:
            data = line.strip()
            numbers = data.split(",")
            first_number, first_connection = numbers[0].split("-")
            numbers[0] = first_connection
            
            for number in numbers:
                connections[int(first_number)].append(int(number))
                connections[int(number)].append(int(first_number))

    return connections


def cut(connections, a, b):
    connections[a].remove(b)
    connections[b].remove(a)


def get_common_neighbour(connections, a, b):
    for node1 in connections[a]:
        for node2 in connections[b]:
            if node1 == node2:
                return node1


def find_corner(connections):
    for node in connections:
        if len(connections[node]) == 2:
            return node


def top_neighbour_coordinates(coordinates):
    return (coordinates[0] + 1, coordinates[1])


def right_neighbour_coordinates(coordinates):
    return (coordinates[0], coordinates[1] + 1)


def add_coordinates(seen, node_by_coordinate, coordinates, coordinate, node):
    seen.add(node)
    node_by_coordinate[coordinate] = node
    coordinates[node] = coordinate


def find_coordinates(filename, node):
    connections = parse(filename)
    corner = find_corner(connections)
    seen = {corner}
    square_side = math.isqrt(len(connections))
    node_by_coordinate = {(0, 0): corner}
    coordinates = {corner: (0, 0)}

    column = 0
    while 1 not in seen or 2 not in seen or 3 not in seen or node not in seen:
        bottom_node = node_by_coordinate[(0, column)]

        if column == 0:
            right_neighbour, top_neighbour = connections[corner]
            add_coordinates(seen, node_by_coordinate, coordinates, right_neighbour_coordinates((0, column)), right_neighbour)
            add_coordinates(seen, node_by_coordinate, coordinates, top_neighbour_coordinates((0, column)), top_neighbour)

            cut(connections, bottom_node, right_neighbour)
            cut(connections, bottom_node, top_neighbour)

            for row in range(square_side - 1):
                common_neighbour = get_common_neighbour(connections, right_neighbour, top_neighbour)
                add_coordinates(seen, node_by_coordinate, coordinates, right_neighbour_coordinates(coordinates[top_neighbour]), common_neighbour)

                cut(connections, right_neighbour, common_neighbour)
                cut(connections, top_neighbour, common_neighbour)

                right_neighbour = common_neighbour

                if row < square_side - 2:
                    current_neighbour = top_neighbour
                    top_neighbour = next(iter(connections[current_neighbour]))
                    cut(connections, current_neighbour, top_neighbour)
                    add_coordinates(seen, node_by_coordinate, coordinates, top_neighbour_coordinates(coordinates[current_neighbour]), top_neighbour)

        else:
            right_neighbour = next(iter(connections[bottom_node]))
            cut(connections, bottom_node, right_neighbour)
            add_coordinates(seen, node_by_coordinate, coordinates, right_neighbour_coordinates((0, column)), right_neighbour)

            for row in range(1, square_side):
                top_neighbour = node_by_coordinate[(row, column)]
                right_below = node_by_coordinate[(row - 1, column + 1)]
                common_neighbour = get_common_neighbour(connections, right_below, top_neighbour)
                add_coordinates(seen, node_by_coordinate, coordinates, (row, column + 1), common_neighbour)

                cut(connections, right_below, common_neighbour)
                cut(connections, top_neighbour, common_neighbour)

        column += 1

    return coordinates


TARGETS = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

TRANSFORMS = [
    lambda x, y: ( x,  y),
    lambda x, y: (-x,  y),
    lambda x, y: ( x, -y),
    lambda x, y: (-x, -y),
    lambda x, y: ( y,  x),
    lambda x, y: (-y,  x),
    lambda x, y: ( y, -x),
    lambda x, y: (-y, -x),
]


def orient(coordinates, node):
    results = set()
    for transform in TRANSFORMS:
        x1, y1 = transform(*coordinates[1])
        dx, dy = TARGETS[1][0] - x1, TARGETS[1][1] - y1

        def apply(n):
            x, y = transform(*coordinates[n])
            return (x + dx, y + dy)

        if apply(2) == TARGETS[2] and apply(3) == TARGETS[3]:
            results.add(apply(node))
    print(results)
    return next(iter(results))


if __name__ == "__main__":
    coordinates = find_coordinates("input.txt", 2026)
    x, y = orient(coordinates, 2026)
    print(f"{x},{y}")