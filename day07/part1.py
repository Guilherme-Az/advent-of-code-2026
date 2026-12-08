from collections import defaultdict

def parse(filename):
    coordinates = {}
    depends_on = defaultdict(list)
    with open(filename, "r", encoding = "utf-8") as file:
        for line in file:
            data = line.strip().split()
            
            if data[1] == "is" and data[2] == "at": # "A is at X,Y"
                x,y = data[3].split(",")
                coordinates[data[0]] = [int(x),int(y)]
                continue

            elif data[3] == "from": # "A is +x,-y from B"
                x, y = [int(x) for x in data[2].split(",")]
                if data[4] in coordinates: # "A is +x,-y from B"
                    applyFrom(coordinates, data[0], data[4], x, y)
                    continue
                
                depends_on[data[0]] = [data[4], x, y]
                continue

            elif data[2] == "between": # A is between B and C
                if data[3] in coordinates and data[5] in coordinates:
                    applyBetween (coordinates, data[0], data[3], data[5])
                    continue

                depends_on[data[0]].append(data[3])
                depends_on[data[0]].append(data[5])      
                continue
    
    return coordinates, depends_on


def applyFrom(coordinates, a, b, x, y): # "a is +x,-y from B"
    coordinates[a] = [coordinates[b][0] + x, coordinates[b][1] + y]


def applyBetween(coordinates, a, b, c): # A is between B and C
    xA = (coordinates[c][0] + coordinates[b][0]) / 2
    yA = (coordinates[c][1] + coordinates[b][1]) / 2
    coordinates[a] = [xA, yA]


if __name__ == "__main__":
    coordinates, depends_on = parse("input.txt")

    while "SHOVEL" not in coordinates:
        for node in list(depends_on):
            if len(depends_on[node]) == 2:
                b, c = depends_on[node][0], depends_on[node][1]
                if b in coordinates and c in coordinates:
                    applyBetween(coordinates, node, b, c)
                    del depends_on[node]

            elif len(depends_on[node]) == 3:
                b = depends_on[node][0]
                if b in coordinates:
                    applyFrom(coordinates, node, b, depends_on[node][1], depends_on[node][2])
                    del depends_on[node]

    print(coordinates["SHOVEL"])