from reader import read_problem
from itertools import product


def is_edge(l, connections):
    return len(connections[l]) < 3


def main():
    connections = read_problem("input.txt")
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

    candidates = []
    for c in all_connections:
        # print("{} has {}".format(c, all_connections[c]))
        if len(all_connections[c]) == 4:
            candidates.append(c)

    for c in candidates:
        queue = [c]
        visited = set()
        visited.add(c)
        parents = {c: None}
        edges = []
        found_edges = False

        while len(queue) > 0:
            current = queue.pop(0)

            neighbours = all_connections[current]

            if is_edge(current, all_connections):
                
                # print("{} is edge".format(current))
                # print(all_connections[current])
                edges.append(current)

            for n in neighbours:
                if n not in visited:
                    visited.add(n)
                    queue.append(n)
                    parents[n] = current
            
            if len(edges) >= 4:
                found_edges = True
                break

        if found_edges:
            all_path = []
            for e in edges:
                path = []
                curr_node = e
                while curr_node != c:
                    path.append(parents[curr_node])
                    curr_node = parents[curr_node]

                all_path.append(path)


            is_middle = True

            for i in range(len(all_path) - 1):
                if len(all_path[i]) != len(all_path[i+1]):
                    is_middle = False
                    break

            if is_middle:
                print("Result: ", c)
                return

    

main()