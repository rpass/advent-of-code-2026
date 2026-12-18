import re


def parse_instructions(instructions: str):
    print(f"{instructions=}")
    pattern = r"(\d+)-(.*)"
    x = {}
    for i in instructions.splitlines():
        print(f"{i=}")
        if m := re.fullmatch(pattern, i):
            print(f"{m=}")
            groups  = m.groups()
            print(f"{groups=}")
            x[int(groups[0])] = list(map(int, groups[1].split(",")))
    print(f"{x=}")
    return x

def find_neighbours(instructions: str) -> dict[int,list[int]]:
    x = parse_instructions(instructions)
    return x

def middle_light(input: str) -> int:
    neighbours = find_neighbours(input)
    corners = []
    for (node, neighs) in neighbours.items():
        if len(neighs) == 2:
            corners.append(node)
    middle_found = False
    middle_node: int | None = None
    assert len(corners) == 4
    while not middle_found:
        raise NotImplementedError
        # corner_neighbours = neighbours[]
    return 0

if __name__=="__main__":
    puzzle_input = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
    middle_light(puzzle_input)
