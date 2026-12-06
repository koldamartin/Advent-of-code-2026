from itertools import product

with open("input.txt", "r") as f:
    inputs = [line.strip() for line in f.readlines()]

possible_colors = ["r", "g", "b", "v", "y", "o"]

def is_same(a, b):
    if len(a) != len(b):
        return False
    return all(x == y or x == "?" or y == "?" for x, y in zip(a, b))

solution_A = 0

for line in inputs:

    match_solution = ""
    matching_solution_no = 0

    for i in range(1, 20):
        list_of_lists = []
        for j in range(0, len(line), i):
            list_of_lists.append(line[j:j + i])

        if len(list_of_lists) > 1:
            if len(list_of_lists[-1]) != len(list_of_lists[-2]):
                list_of_lists[-1] = list_of_lists[-1] + "?" * (len(list_of_lists[-2]) - len(list_of_lists[-1]))


        combs = [''.join(comb) for comb in product(possible_colors, repeat=i)]

        for comb in combs:

            same = True

            for j in range(len(list_of_lists)):
                if is_same(comb, list_of_lists[j]) == False:
                    same = False
                    break
            if same == True:
                match_solution = comb
                matching_solution_no = len(match_solution)
                solution_A += matching_solution_no
                print(f"Matching solution: {match_solution}")
                break

        if match_solution:
            print(f" Lists of lists for {line} in i={i}: {list_of_lists}")
            break

    print(f"Matching solution: {match_solution}")
    print(f"Matching solution number: {matching_solution_no}\n\n")

print(f"Solution A: {solution_A}")