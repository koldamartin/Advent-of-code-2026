with open("input.txt", "r") as f:
    puzzle_input = "".join(line.strip() for line in f.readlines())

for i in range(1, 2001):
    # divide input into chunks of length i
    chunks = [puzzle_input[j:j + i] for j in range(0, len(puzzle_input), i)]

    positions_ok = True
    for pos in range(i):
        chars_at_pos = [chunk[pos] for chunk in chunks if pos < len(chunk)]
        
        # Extract only non-"?" characters
        non_wild = [c for c in chars_at_pos if c != "?"]
        
        # all characters must be identical
        if len(non_wild) > 0 and len(set(non_wild)) != 1:
            positions_ok = False
            break
    
    if positions_ok:
        print(f"[i={i}] ALL positions match → sequence_length = {i}")
        sequence_length = i
        break

print(f"\nFinal answer: {sequence_length}")
