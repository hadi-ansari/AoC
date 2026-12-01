from reader import read_problem


def main():
    result = 1
    ids = read_problem("input.txt")
    id_accurance = {}
    unique_ids = set(ids)

    for unique_id in unique_ids:
        id_accurance[unique_id] = ids.count(unique_id)


    final_ids = []
    for _ in range(3):
        max_id = min(id_accurance, key=lambda k: id_accurance[k])
        del id_accurance[max_id]
        final_ids.append(max_id)

    
    for final_id in final_ids:
        result *= int(final_id)

    print("Result: ", result)
    
main()