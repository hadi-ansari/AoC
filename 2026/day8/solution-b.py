from reader import read_problem


def apply_step(str, step):
    start = step - 1
    end = start + step
    letters = str[start:end]
    reversed_letters = letters[::-1]
    return str + reversed_letters



def main():
    seed, passowrd_start_index, password_lenght = read_problem("input.txt")

    current_str = seed
    step = 1

    while len(current_str) < passowrd_start_index + password_lenght:
        current_str = apply_step(current_str, step)
        # print("Step {}:  {}".format(step, current_str))
        step += 1

    print(current_str[passowrd_start_index - 1: passowrd_start_index + password_lenght - 1])

main()