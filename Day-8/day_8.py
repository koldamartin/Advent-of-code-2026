with open("input.txt", "r") as file:
    seed = file.readline().strip().split(": ")[1]
    pass_start = int(file.readline().strip().split(": ")[1])
    pass_length = int(file.readline().strip().split(": ")[1])


def perform_step(input_seed: str, step_no: int) -> str:
    letters_to_copy = input_seed[step_no-1:step_no+step_no-1]
    reverse_letters_to_copy = letters_to_copy[::-1]
    output_string = input_seed + reverse_letters_to_copy
    return output_string


current_seed = seed
for i in range(1,200):
    current_seed = perform_step(current_seed, i)

solution_A = current_seed[pass_start-1:pass_start+pass_length-1]
print(f"Solution A: {solution_A}")