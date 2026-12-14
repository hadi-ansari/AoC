from reader import read_problem
import sys

MAX_DIGITS = 4

sys.setrecursionlimit(20000)


def calculate_oct(current_number):
    result = str(oct(int(current_number)))[2:]
    if len(result) > MAX_DIGITS:
        return current_number
    return result

def calculate_mult(current_number, val):
    result = str(int(current_number) * val)
    if len(result) > MAX_DIGITS:
        return current_number
    return result

def calculate_div(current_number, val):
    return str(int(current_number) // val)

def calculate_replace(current_number, val_1, val_2):
    return current_number.replace(val_1, val_2)

def calculate_bksp(current_number):
    if len(current_number) <= 1:
        return "0"
    return current_number[:-1]

def calculate_append(current_number, val):
    result = str(int(current_number + val))
    if len(result) > MAX_DIGITS:
        return current_number
    
    return result

def calculate(current_number, button):
    if "oct" in button:
        return calculate_oct(current_number)
    if "*" in button:
        return calculate_mult(current_number, int(button[2:3]))
    if "/" in button:
        return calculate_div(current_number, int(button[2:3]))
    if "->" in button:
        return calculate_replace(current_number, button[1:2], button[4:5])
    if "bksp" in button:
        return calculate_bksp(current_number)
    
    return calculate_append(current_number, button[1:2])


def get_possible_numbers(buttons, current_number, seen):
    for b in buttons:
        new_number = calculate(current_number, b)
        if new_number == current_number or new_number in seen:
            continue
    
        seen.add(new_number)

        seen.union(get_possible_numbers(buttons, new_number, seen))

    return seen


def main():
    result = 0
        
    buttons = read_problem("input.txt")
    possible_numbers = get_possible_numbers(buttons, "0", set())
    for i in range(10000):
        if str(i) in possible_numbers:
            result += i


    print("Result is ", result)
    
main()