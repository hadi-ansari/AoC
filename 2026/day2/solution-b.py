from reader import read_problem


def find_total_steps(program):
    total_steps = 0
    current_color = "r"

    for i in range(len(program)):
        next_instruction = program[i]
        current_steps = 0

        while True:
            current_color = next_color(current_color)
            current_steps += 1
            if current_color == next_instruction:
                break

        total_steps += current_steps

    return total_steps


def next_color(current_color):
    waypoints = list("roygbv")

    for i in range(len(waypoints)):
        if current_color == waypoints[i]:
            if i < len(waypoints) - 1:
                return waypoints[i + 1]
            else:
                return waypoints[0]


def prev_color(current_color):
    waypoints = list("roygbv")

    for i in range(len(waypoints)):
        if current_color == waypoints[i]:
            if i > 0:
                return waypoints[i - 1]
            else:
                return waypoints[len(waypoints) - 1]


def get_furthest_color(current_color, available_instructions):
    if len(available_instructions) == 1:
        return available_instructions[0]

    furthest_color = current_color
    while True:
        if furthest_color in available_instructions:
            return furthest_color
        furthest_color = prev_color(furthest_color)

            

def main():
    rearranged_program = []
    program = read_problem("input.txt")

    current_color = "r"
    available_instructions = program

    while True:
        furthest_color = get_furthest_color(current_color, available_instructions)
        rearranged_program.append(furthest_color)
        available_instructions.remove(furthest_color)

        if len(available_instructions) == 0:
            break


    print("Total: ", find_total_steps(rearranged_program))


    
main()