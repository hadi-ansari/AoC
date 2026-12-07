def read_problem(file_name):
    input_file = open(file_name)

    lines = input_file.readlines()

    connections = {}

    for l in lines:
        light_id, light_connections = l.split("-")

        light_connections = light_connections.strip().split(",")

        if light_id not in light_connections:
            connections[light_id] = light_connections
        else:
            temp = list(set(connections[light_id].extend(light_connections)))
            connections[light_id] = temp
    input_file.close()

    return connections