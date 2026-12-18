from pathlib import Path
# p is the length of the instruction pattern
def is_valid(barcode: str, p: int) -> bool:
    groups = {}
    for i in range(len(barcode)):
        char = barcode[i]
        if char == '?':
            pass
        elif i%p in groups:
            groups[i%p].append(char)
        else:
            groups[i%p] = [char]
    return all(len(list(set(group))) == 1 for group in [*groups.values()])

def min_instructions(barcode: str) -> int:
    p=1
    while p < len(barcode):
        if is_valid(barcode, p):
            return p
        else:
            p += 1
    return p

if __name__=="__main__":
    with open(Path(__file__).with_name("input.txt"), 'r') as file:
        inputs = file.read().splitlines()

    print("part 1:")
    print(sum([min_instructions(row) for row in inputs if row]))

    print("part 2:")
    print(min_instructions("".join(inputs)))
