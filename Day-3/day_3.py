with open("input.txt", "r") as f:
    input_list = f.read().split("\n")

print(input_list)

def is_cross(position_x, position_y) -> bool:
    if input_list[position_y][position_x] == "#":
        return True
    return False

def is_square(start_x, start_y, dimension) -> bool:
    if not is_cross(start_x, start_y):
        return False
    if not is_cross(start_x, start_y + dimension - 1):
        return False
    if not is_cross(start_x + dimension - 1, start_y):
        return False
    if not is_cross(start_x + dimension - 1, start_y + dimension - 1):
        return False
    if dimension == 1:
        return False
    return True

no_of_squares = 0


for row in (range(len(input_list))):
    for col in (range(len(input_list))):
        for dimension in range(1, len(input_list)+1):
            if dimension > len(input_list) - col or dimension > len(input_list) - row:
                continue
            if is_square(col, row, dimension):
                print(f"Found square at row:{row}, col:{col}, dimension:{dimension}")
                no_of_squares += 1

print(f"Number of squares: {no_of_squares}")
