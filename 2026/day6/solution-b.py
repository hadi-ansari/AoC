from reader import read_problem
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

# id: 3 -> (1,2)
def get_light_position(positions, light):
    for key in positions:
        if positions[key] == light:
            return key

    return None

def find_positions(grid, known, target_id):
    transformations = [
        lambda x, y: (x, y),    # Original
        lambda x, y: (-y, x),   # Rotate 90° to the right
        lambda x, y: (-x, -y),  # Rotate 180°
        lambda x, y: (y, -x),   # Rotate 90° to the left
        lambda x, y: (-x, y),   # Flip horizontally (left <-> right)
        lambda x, y: (x, -y),   # Flip vertically (top <-> bottom)
        lambda x, y: (y, x),    # Flip diagonally (swap X and Y)
        lambda x, y: (-y, -x)   # Flip anti-diagonally (swap and negate X and Y)
    ]

    for transform in transformations:
        # Find the shift for x and y in each transform
        first_id = "1"
        x, y = transform(grid[first_id][X_INDEX], grid[first_id][Y_INDEX])
        expected_x, expected_y = known[first_id]
        tx = expected_x - x
        ty = expected_y - y

        # Validate all known positions
        is_valid = True
        for k in known:
            x, y = grid[k]
            x, y = transform(x, y)
            x = x + tx
            y = y + ty
            
            expected_x, expected_y = known[k]

            if x != expected_x or y != expected_y:
                is_valid = False
                break

        if is_valid == True:
            x, y = transform(grid[target_id][X_INDEX], grid[target_id][Y_INDEX])
            x = x + tx
            y = y + ty

            return (x, y)


def find_solution(connections, corner, grid_size, known, goal):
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
        occupy_slot(grid, current_pos)
        current_connections = connections[current]
        slots = get_slots(grid, grid_size, current_pos)

        for c in current_connections:
                if c in visited:
                    continue

                queue.append(c)
                visited.add(c)
                slots = get_slots(grid, grid_size, current_pos)

                occupied_slot = None
                # Assign first slot to the light id
                if len(slots) > 0:
                    occupied_slot = slots[0]
                    positions[occupied_slot] = c 
                    occupy_slot(grid, occupied_slot)
                    slots.pop(0)

                # From remaining slots check if there is a 
                # slot which satisfy the connections criteria
                # (has a common neighbor with this connection)
                for s in slots:
                    slot_neighbors = get_neighbors(grid, grid_size, s)
                    # print("neighbors of {} are {}".format(s, slot_neighbors))

                    found = False
                    for sn in slot_neighbors:
                        if sn == occupied_slot:
                            continue
                        sn_connections = connections[positions[sn]]

                        if c in sn_connections:
                            if occupied_slot not in get_neighbors(grid, grid_size, sn):
                                release_slot(grid, occupied_slot)
                                occupy_slot(grid, s)
                                del positions[occupied_slot]
                                positions[s] = c
                                found = True
                                break
                        
                        if found:
                            break

    
    new_grid = {}
    for key, value in positions.items():
        new_grid[value] = key

    print(find_positions(new_grid, known, goal))

    
def is_edge(l, connections):
    return len(connections[l]) < 3


def main():
    connections = read_problem("input.txt")
    all_connections = {}

    for k in connections:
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
   
    for c in all_connections:
        if len(all_connections[c]) == 2:
            first_cornet = c
            break
    
    known = {
        "1": (47,30),
        "2": (29,59),
        "3": (56,35)
    }

    goal = "2026"

    find_solution(all_connections, first_cornet, grid_size, known, goal)



    

  
    

main()