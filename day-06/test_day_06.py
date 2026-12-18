import importlib.util
from pathlib import Path
import re

import pytest

# "day-06.py" isn't a valid module name, so load it by path.
_spec = importlib.util.spec_from_file_location(
    "day_06", Path(__file__).with_name("day-06.py")
)
assert _spec and _spec.loader
day06 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(day06)

EXAMPLE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def test_example_middle_light_is_6():
    assert day06.middle_light(EXAMPLE) == 6


def test_trailing_newline_is_optional():
    assert day06.middle_light(EXAMPLE.rstrip("\n")) == 6


@pytest.mark.parametrize(
    "manual, expected",
    [
        # 3x3 grid, ids 1..9 row-major; middle is 5
        ("1-2,4\n2-3,5\n3-6\n4-5,7\n5-6,8\n6-9\n7-8\n8-9", 5),
        # 1x1 grid: a single light is trivially the middle
        ("1-", 1),
    ],
)
def test_other_grids(manual, expected):
    assert day06.middle_light(manual) == expected

def test_find_neighbours():
    instructions = EXAMPLE.splitlines()
    print(f"{instructions=}")
    pattern = r"(\d+)-(.*)"
    x = {}
    for i in instructions:
        if m := re.fullmatch(pattern, i):
            groups  = m.groups()
            print(f"{groups=}")
            x[int(groups[0])] = map(int, groups[1].split(","))
    print(f"{x=}")
