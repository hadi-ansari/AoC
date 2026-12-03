from reader import read_problem


def next_color(current_color):
    waypoints = list("roygbv")

    for i in range(len(waypoints)):
        if current_color == waypoints[i]:
            if i < len(waypoints) - 1:
                return waypoints[i + 1]
            else:
                return waypoints[0]
            

def main():
    total_steps = 0
    program = read_problem("input.txt")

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


    print("Total: ", total_steps)
    
main()