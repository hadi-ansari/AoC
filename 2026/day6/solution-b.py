from reader import read_problem
from itertools import product
import math

X_INDEX = 0
Y_INDEX = 1


def occupy_slot(grid, slot):
    grid.add(slot)

def release_slot(grid, slot):
    grid.remove(slot)

def get_slots(grid, grid_size, light):
    slots = []

    if light[X_INDEX] - 1 >= 0 and not ((light[X_INDEX] - 1, light[Y_INDEX]) in grid):
        slots.append((light[X_INDEX] - 1, light[Y_INDEX]))
    
    if light[X_INDEX] + 1 <= grid_size and not ((light[X_INDEX] + 1, light[Y_INDEX]) in grid):
        slots.append((light[X_INDEX] + 1, light[Y_INDEX]))

    if light[Y_INDEX] - 1 >= 0 and not ((light[X_INDEX], light[Y_INDEX] - 1) in grid):
        slots.append((light[X_INDEX], light[Y_INDEX] - 1))

    if light[Y_INDEX] + 1 <= grid_size and not ((light[X_INDEX], light[Y_INDEX] + 1) in grid):
        slots.append((light[X_INDEX], light[Y_INDEX] + 1))

    print()
    return slots


def get_neighbors(grid, grid_size, light):
    neighbors = []

    if light[X_INDEX] - 1 >= 0 and ((light[X_INDEX] - 1, light[Y_INDEX]) in grid):
        neighbors.append((light[X_INDEX] - 1, light[Y_INDEX]))
    
    if light[X_INDEX] + 1 <= grid_size and ((light[X_INDEX] + 1, light[Y_INDEX]) in grid):
        neighbors.append((light[X_INDEX] + 1, light[Y_INDEX]))

    if light[Y_INDEX] - 1 >= 0 and ((light[X_INDEX], light[Y_INDEX] - 1) in grid):
        neighbors.append((light[X_INDEX], light[Y_INDEX] - 1))

    if light[Y_INDEX] + 1 <= grid_size and ((light[X_INDEX], light[Y_INDEX] + 1) in grid):
        neighbors.append((light[X_INDEX], light[Y_INDEX] + 1))

    return neighbors


def draw_grid_2(grid_size, positions):
    for y in range(grid_size + 1):
        row = []
        for x in range(grid_size + 1):
            if (x, y) in positions:
                row.append(positions[(x,y)])
            else:
                row.append(".")
        print(row)


# id: 3 -> (1,2)
def get_light_position(positions, light):
    for key in positions:
        if positions[key] == light:
            return key

    return None

def draw_grid(connections, corner, grid_size):
    queue = []
    queue.append(corner)
    grid = set()
    positions = {}
    positions[(0,0)] = corner
    visited = set()
    visited.add(corner)

    while len(queue) > 0:
        current = queue.pop(0)
        current_pos = get_light_position(positions, current)
        
        print()
        print("Current {}".format(current))
        print("=" * 40)

        occupy_slot(grid, current_pos)

        print("grid:" ,grid)
        current_connections = connections[current]
        

        slots = get_slots(grid, grid_size, current_pos)
        print("Available slots {}".format(slots))

        neighbors = get_neighbors(grid, grid_size, current_pos)
        print("Neighbors {}".format(neighbors))


        print("Connections {}".format(current_connections))
        for c in current_connections:
                if c in visited:
                    continue
                
                print()
                print("Adding {}".format(c))
                print("*" * 40)
                

                queue.append(c)
                visited.add(c)

                print("grid start of iteration ", grid)
                slots = get_slots(grid, grid_size, current_pos)

                print("Available slots: {} ".format(slots))
                occupied_slot = None
                # Assign first slot to the light id
                if len(slots) > 0:
                    occupied_slot = slots[0]
                    positions[occupied_slot] = c 
                    occupy_slot(grid, occupied_slot)
                    slots.pop(0)
                    print("assign {} to {}".format(c, occupied_slot))

                print("Available slots after assignment: {} ".format(slots))
                

                # From remaining slots check if there is a 
                # slot which satisfy the connections criteria
                # (has a common neighbor with this connection)
                for s in slots:
                    slot_neighbors = get_neighbors(grid, grid_size, s)
                    print("neighbors of {} are {}".format(s, slot_neighbors))

                    found = False
                    for sn in slot_neighbors:
                        if sn == occupied_slot:
                            continue
                        print("Investigating the {}".format(sn))
                        sn_connections = connections[positions[sn]]
                        print("sn connections", sn_connections)
                        print("positions ", positions)

                        if c in sn_connections:
                            print("FOUND a common neighbor in {}".format(sn))
                            if occupied_slot not in get_neighbors(grid, grid_size, sn):
                                release_slot(grid, occupied_slot)
                                print("FOUND ", grid)
                                occupy_slot(grid, s)
                                del positions[occupied_slot]
                                positions[s] = c
                                found = True
                                break
                            else: 
                                print("Already neighbor")

                        if found:
                            break

                print("posistions", positions)
                print("grid end of iteration ", grid)

        draw_grid_2(grid_size, positions)

def is_edge(l, connections):
    return len(connections[l]) < 3


def main():
    connections = read_problem("input-example.txt")
    all_connections = {}

    for k in connections:
        # print("{} has {}".format(k, connections[k]))
        if k not in all_connections:
            all_connections[k] = connections[k]
        else:
            temp = all_connections[k]
            temp.extend(connections[k])
            all_connections[k] = list(set(temp))

        for k2 in connections[k]:
            if k2 not in all_connections:
                all_connections[k2] = [k]
            else:
                temp = all_connections[k2]
                temp.append(k)
                temp = list(set(temp))
                all_connections[k2] = temp


    grid_size = int(math.sqrt(len(all_connections))) - 1
    print("Grid size is {}".format(grid_size))

    # for c in all_connections:
    #     print("{} has connections {}".format(c, all_connections[c]))
   
    first_cornet = '4'
    for c in all_connections:
        if len(all_connections[c]) == 2:
            # TODO: uncomment next line for real solution
            first_cornet = c
            break

    draw_grid(all_connections, first_cornet, grid_size)



    

  
    

main()