from pathlib import Path
# program obbvb
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
# ^ initial robot position
#
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#  ^ robot travels distance 1 to next orange waypoint
#
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#     ^ robot travels distance 3 to next blue waypoint
#
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#           ^ robot travels distance 6 to next blue waypoint
#
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#            ^ robot travels distance 1 to next violet waypoint
#
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#                 ^ robot travels distance 5 to next blue waypoint
#

# waypoint repeating pattern: roygbv (len 6)
# distance travelled is cumulative distance from one waypoint to the next

def naive_solve(program: str) -> int:
    # using indexes to map chars to positions to make math easier
    # a full rotation adds 6 to the distance
    # a travel to a higher index adds the diff (5->6 = +1)
    # a travel to a lesser index adds the diff with a bias of 6 (5->4 = -1 + 6)

    # step 1: map the program into a sequence of indexes in the roygbv pattern
    program_steps = list(program)
    print(f"steps: {program_steps}")
    idx_program = ["roygbv".index(step) for step in program_steps]
    idx_program = sort_for_longest(idx_program)
    print(f"idx program: {idx_program}")

    distance = 0
    cursor = 0
    for step in idx_program:
        if cursor < step:
            distance += step - cursor
        elif cursor == step:
            distance += 6
        else:
            distance += step - cursor + 6
        cursor = step

    return distance

def sort_for_longest(program: list[int]) -> list[int]:
    # roygbv
    # because we start on r, the best move would be another r (+6), second best would be 'v' (+5), 'b' (+4) etc.
    # scores would be [6,1,2,3,4,5] which is simply the indexes + 1, rotated right.
    assert len(program) > 1
    indexes = list(range(len("roygbv")))
    scores = indexes[-1:] + indexes[:-1]
    scores = [score + 1 for score in scores]
    sorted_program = sorted(program, key=lambda step: scores[step], reverse=True)
    print(f"sorted program: {sorted_program[:50]}")
    return sorted_program

if __name__=="__main__":
    print("day 2")
    with open(Path(__file__).with_name("input.txt"), 'r') as file:
        program = file.read()[:-1]
    print(f"program: {program}")
    solution = naive_solve(program)
    expected_answer = 11
    assert solution == expected_answer, f"{solution} is not {expected_answer}"
