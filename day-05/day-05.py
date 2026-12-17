import re
from argparse import ArgumentError


def toOct(input: int) -> int:
    return int(format(input, "o"))

def bksp(input: int) -> int:
    return input // 10

def replace(input: int, a: int, b: int) -> int:
    return int(str(input).replace(str(a), str(b)))

def appendDigit(input: int, a: int) -> int:
    return input * 10 + a

def multiply(input: int, factor: int) -> int:
    return input * factor

def divide(input: int, divisor: int) -> int:
    return input // divisor

fn_map = {
    r"\[oct\]": toOct,
    r"\[bksp\]": bksp,
    r"\[(\d)\]": appendDigit,
    r"\[\*(\d)\]": multiply,
    r"\[/(\d)\]": divide,
    r"\[(\d)->(\d)\]": replace,
}

def calculate(input: str) -> int:
    state = 0
    for cmd in input.split(" "):
        for pattern, fn in fn_map.items():
            m = re.fullmatch(pattern, cmd)
            if m:
                args = map(int, m.groups())
                state = fn(state, *args)
    return state

# For a selection of buttons, enumerate all possible combinations with n steps
# e.g. if buttons = "[9] [*4] [/3] [oct] [bksp]" len(buttons) = 5
# possible combos with n steps (e.g. n = 3)
# 1. [9] [9] [9] -> 999
# 2. [9] [*4] -> 36
# 3. [*4] [9] -> 9
def find_combos(input: str, steps: int):
    buttons = input.split(" ")
    print(f"{buttons=}, {steps=}")
    combos=[]
    valid_starter_buttons = []
    for b in buttons:
        if re.fullmatch(r"\[(\d)\]", b) or re.fullmatch(r"\[0->(\d)\]", b):
            print(f"button {b=} matched as valid starter button")
            valid_starter_buttons.append(b)

    for i in valid_starter_buttons:
        for j in buttons + [None]:
            for k in buttons + [None]:
                combo = [b for b in [i,j,k] if b]
                print(f"adding combo: {combo}")
                combos.append(combo)
    print(f"found {len(combos)} combos")
    return combos

def find_combos_v2(input: str):
    # limit is the display size of 4 digits
    return []


def press(button: str, value: int) -> int:
    new_value = 0
    for pattern, fn in fn_map.items():
        m = re.fullmatch(pattern, button)
        if m:
            args = map(int, m.groups())
            new_value = fn(value, *args)
            break

    return new_value

if __name__ == "__main__":
    """
    Thinking of this problem as a graph problem.
    Each node is a number possible on the 4-digit display.
    Paths traverse from one node to another by pressing the buttons.
    We build up the graph by starting at node=0 and applying each button's operation to that node to calculate new nodes.
    These new nodes get added to a "to_visit" queue.
    node=0 gets added to a "visited" list.
    The algorithm loops by popping a "to_visit" node off the queue and repeating the above steps.
    The algorithm terminates when the "to_visit" queue is empty.
    """

    test_inp = "[1->9] [7] [9] [*5] [bksp] [*9] [oct] [/3] [0->4]"
    # test_inp = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    # combos = find_combos(test_inp, steps=3)
    # results = [calculate(" ".join(c)) for c in combos]
    # print(f"{results=}")
    # s = sum(map(int, list(set(results))))
    # print(f"{s}")
    visited_nodes = []
    seen = {0}
    todo_list = [0]
    buttons = test_inp.split(" ")

    while todo_list:
        current_node = todo_list.pop()
        for button in buttons:
            new_node = press(button, value=current_node)
            if new_node not in seen and new_node <= 9999:
                seen.add(new_node)
                todo_list.append(new_node)

    print(sum(seen))
