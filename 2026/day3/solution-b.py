from reader import read_problem

X_INDEX = 0
Y_INDEX = 1

def draw_map(map):
    for l in map:
        print(l)


def is_square(pos, map):
    squares = 0

    for y in range(pos[Y_INDEX], len(map)): 
        for x in range(pos[X_INDEX] + 1, len(map[pos[Y_INDEX]])):
            if map[y][x] == "#":
                x_distance = abs(x - pos[X_INDEX])
                y_distance = abs(y - pos[Y_INDEX])

                bottom_left = (pos[X_INDEX] - y_distance, pos[Y_INDEX] + x_distance)
                bottom_right = (x - y_distance, y + x_distance)

                if bottom_left[Y_INDEX] < len(map) and bottom_left[X_INDEX] >= 0 and map[bottom_left[Y_INDEX]][bottom_left[X_INDEX]] == "#" and bottom_right[Y_INDEX] < len(map) and bottom_right[X_INDEX] >= 0 and map[bottom_right[Y_INDEX]][bottom_right[X_INDEX]] == "#":
                    squares += 1


    return squares

def main():
    result = 0

    map = read_problem("input.txt")

    for y in range(len(map)):
        for x in range(len(map[y])):
            current_pos = (x, y)
            if map[current_pos[Y_INDEX]][current_pos[X_INDEX]] == "#":
                result += is_square(current_pos, map)

    print("Result: ", result)
    
main()