from collections import defaultdict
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


def common_neighbour(connections, a, b):
    for node1 in connections[a]:
        for node2 in connections[b]:
            if node1 == node2:
                return node1


def find_corner(connections):
    for node in connections:
        if len(connections[node]) == 2:
            return node


def find_middle(filename):
    connections = parse(filename)
    square_side = math.isqrt(len(connections))
    corner = find_corner(connections)
    
    first_node = connections[corner][0]
    second_node = connections[corner][1]
    cut(connections, corner, first_node)
    cut(connections, corner, second_node)
    middle = common_neighbour(connections, first_node, second_node)
    
    row = 1

    while row < square_side // 2:
        node = common_neighbour(connections, first_node, second_node)
        cut(connections, first_node, node)
        cut(connections, second_node, node)
        second_node = node
        connections[connections[first_node][0]].remove(first_node)
        first_node = connections[first_node][0]
        
        row += 1

    column = 1

    while column < square_side // 2:
        node = common_neighbour(connections, first_node, second_node)
        cut(connections, first_node, node)
        cut(connections, second_node, node)
        first_node = node

        for next_node1 in connections[second_node]:
                for next_node2 in connections[first_node]:
                    if next_node2 in connections[next_node1]:
                        connections[next_node1].remove(second_node)
                        second_node = next_node1
                        if column == square_side // 2 - 1:
                            middle = next_node2

        column += 1

    return middle


if __name__ == "__main__":
    print(find_middle("input.txt"))