from reader_b import read_problem
from sympy import symbols, Eq, linsolve


def get_point(points, name):
    if name in points:
        return points[name]

    x, y = symbols(f"{name}_x {name}_y")

    points[name] = (x, y)
    return (x, y)

def main():
    points = {}
    equations = []

    instructions = read_problem("input.txt")

    for instruction in instructions:
        if "from" in instruction:
            target_var_name = instruction.split()[0]
            from_var_name = instruction.split()[-1]

            target_var_x, target_var_y = get_point(points, target_var_name)
            from_var_x, from_var_y = get_point(points, from_var_name)

            diff = instruction.split()[2].split(",")
            x_diff = int(diff[0])
            y_diff = int(diff[1])

            equations.append(Eq(from_var_x + x_diff, target_var_x))
            equations.append(Eq(from_var_y + y_diff, target_var_y))

        elif "between" in instruction:
            first_point_name = instruction.split()[3]
            second_point_name = instruction.split()[-1]
            between_point_name = instruction.split()[0]

            first_point_var_x, first_point_var_y = get_point(points, first_point_name)
            second_point_var_x, second_point_var_y = get_point(points, second_point_name)
            between_point_var_x, between_point_var_y = get_point(points, between_point_name)

            equations.append(Eq((first_point_var_x + second_point_var_x) / 2, between_point_var_x))
            equations.append(Eq((first_point_var_y + second_point_var_y) / 2, between_point_var_y))

        elif "at" in instruction:
            name = instruction.split()[0]
            var_x, var_y = get_point(points, name)

            x = int(instruction.split()[3].split(",")[0])
            y = int(instruction.split()[3].split(",")[1])

            equations.append(Eq(var_x, x))
            equations.append(Eq(var_y, y))

    variables = []

    for key in points:
        variables.extend(points[key])

    result = next(iter(linsolve(equations, variables)))

    if not result:
        print("No result")

    result = dict(zip(variables, result))


    goal_point_x, goal_point_y = get_point(points, "X")
    print("{},{}".format(result[goal_point_x], result[goal_point_y]))


main()