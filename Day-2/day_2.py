# Load th input_example.txt
with open('input.txt', 'r') as file:
    program = file.read()

puzzle_map = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

solution_A = puzzle_map[program[0]]

for i in range(len(program)):
    if i < len(program) - 1:
        step_count = puzzle_map[program[i + 1]] - puzzle_map[program[i]]
        if step_count <= 0:
            step_count += 6
        print(step_count)
        solution_A += step_count


if __name__ == "__main__":
    # Part A
    print(f"Part A: {solution_A}")
