from reader import read_problem


def resolve_location(locations, point):
    print("Resolve location for {}".format(point))
    for instruction in locations[point]:
        print("instruction", instruction)
        if "at" in instruction:
            return instruction["at"]
        elif "from" in instruction:
            x, y = resolve_location(locations, instruction["from"][0])
            return x + instruction["from"][1][0], y + instruction["from"][1][1]
        elif "between" in instruction:
            x_1, y_1 = resolve_location(locations, instruction["between"][0])
            x_2, y_2 = resolve_location(locations, instruction["between"][1])

            return (x_1 + x_2) // 2 , (y_1 + y_2) // 2

def main():

    locations = {}

    locations = read_problem("input.txt")
   
    for key in locations:
        print("point {} has instructions {}".format(key, locations[key]))

    print()
    print(resolve_location(locations, "SHOVEL"))
main()