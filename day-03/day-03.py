from pathlib import Path
import logging
import sys
from dataclasses import dataclass

log = logging.getLogger("day03.v2")

test_inputs = [
    ("""#...#
.....
.....
.....
#...#
""",1),
(""".#..#
.....
.....
.#..#
.....
""",1),
(
""".....
.....
.##..
.##..
.....""",1
),
("""
#.###
.##.#
##.##
.#.#.
.##.#""",5),
(
"""
#####
#####
#####
#####
#####""",50
),
("#######\n" * 7, 196),
]

def count_squares(tree_pattern: str) -> int:
    print(tree_pattern)
    print(tree_pattern.split("\n"))
    field = [[point for point in list(row)] for row in tree_pattern.split("\n") if row]
    print(field)


    # algo
    # obs: iterating through points in a 2-d cartesian plane, you can do a n^2 lookup on (x1,y1),(x2,y1),(x1,y1+(x2-x1)),(x2,y2+(x2-x1))
    # i.e. if points 1 and 2 have trees, lookup points 3 and 4 such that 3 and 4 are vertical distance (1->2) from 1 and 2
    # assuming the field is square
    field_width = len(field[0])
    tree_count = 0
    for i in range(len(field)):
        for j in range(len(field[i])-1):
            point = field[i][j]
            if point == '#':
                for k in range(j+1,field_width):
                    second_point = field[i][k]
                    if second_point == '#':
                        square_length = k-j
                        if i+square_length < field_width:
                            tree = (field[i][j], field[i][k], field[i+square_length][j], field[i+square_length][k]) == ('#','#','#','#')
                            if tree:
                                tree_count += 1

    return tree_count


def v2(tree_pattern: str)->int:
    # a square's corners can be predicted.
    # (x1,y1),(x2,y2),(x3,y3),(x4,y4)
    # where the length of the sides are equal
    # x2-x1 == y3-y1 == y4-y2 == ,.,.
    # if a 5x5 field
    # square (1,1), (1,2),(2,1),(2,2) has side length 1. (1,1),(1+1,1),(1,1+1),(1+1,1+1). We just need 2 points to find all 4.
    # even for rotated squares. If two points (1,1), (3,2) are given, we can calculate the 'translation' between the points (+2,+1)...
    # do we ned the diagonal points? then (1,1),(4,4) we can just swap the xs and ys to get the other corners
    # but does this work in a rotated square?
    # .#... (1,0)
    # ....# (4,1)
    # .....
    # #.... (0,3)
    # ...#. (3,4)
    # OORRR maybe, we just take every set of 4 points that are trees and check if they have 'square-like' translations.
    # but that would be a large sample space - n*(n-1)*(n-2)*(n-3).
    # we're in a discrete plane, for every row translation, we need atleast 1 column translation.
    # i.e. (1,0),(4,1) (+3,+1) must-untranslate to (1,0),(5,0) for a side length of 5. then you can calculate the other corners and translate them?
    # and for any possible corner, you can figure out the possible corners.
    # max rotations possible?
    def square_coordinates(topleft: tuple[int, int], squarelength: int, gridwidth: int):
        if (topleft[0]+squarelength) >= gridwidth or (topleft[1]+squarelength) >= gridwidth:
            return []

        topright = (topleft[0],topleft[1]+squarelength)
        bottomleft = (topleft[0]+squarelength, topleft[1])
        bottomright = (topleft[0]+squarelength, topleft[1]+squarelength)

        return [topleft,topright,bottomleft,bottomright]

    def checksquare(corners, grid):
        cornervalues = [grid[cornerpt[0]][cornerpt[1]] for cornerpt in corners]
        log.debug("    corners=%s values=%s", corners, cornervalues)
        return cornervalues == ['#','#','#','#']

    field = [[point for point in list(row)] for row in tree_pattern.split("\n") if row]
    gridwidth = len(field[0])
    log.debug("grid: %d rows x %d cols", len(field), gridwidth)
    for rownum, row in enumerate(field):
        log.debug("  row %2d: %s", rownum, "".join(row))
    square_count = 0
    for i in range(gridwidth-1):
        for j in range(gridwidth-1):
            squarelength = j-i
            corners = square_coordinates((i,j),squarelength,gridwidth)
            log.debug("step i=%d j=%d topleft=(%d,%d) squarelength=%d", i, j, i, j, squarelength)
            if not corners:
                log.debug("    out of bounds / no corners, skipping")
            square = checksquare(corners, field)
            if square:
                square_count += 1
                log.debug("    SQUARE FOUND -> count=%d", square_count)

    log.debug("v2 total: %d", square_count)
    return square_count

def v3(tree_pattern: str) -> int:
    log.debug("tree pattern:\n%s", tree_pattern)
    rows: list[str] = [row for row in tree_pattern.split("\n")]
    field: list[list[str]] = [list(row) for row in rows if row]

    trees: list[tuple[int,int]] = []
    # field rows = len(field), row index = i
    for i in range(len(field)):
        # field cols = len(field[0]), col index = j
        for j in range(len(field[i])):
            if field[i][j] == '#':
                trees.append((i,j))

    @dataclass
    class Corner:
        x: int
        y: int

        def __repr__(self) -> str:
            return f"Corner({self.x},{self.y})"

        def in_grid(self, maxX: int, maxY: int) -> bool:
            # maxX/maxY are the grid width/height, so valid indices are 0..max-1
            return self.x >= 0 and self.y >= 0 and self.x < maxX and self.y < maxY

        def translate(self, translation: tuple[int,int]) -> "Corner":
            return Corner(x=self.x+translation[0], y=self.y+translation[1])

    @dataclass
    class Square:
        a: Corner
        b: Corner
        c: Corner
        d: Corner

        def __repr__(self) -> str:
            return f"Square({','.join([c.__repr__() for c in [self.a,self.b,self.c,self.d]])})"

        def corners(self) -> tuple[Corner, Corner, Corner, Corner]:
            return (self.a, self.b, self.c, self.d)

        def in_grid(self, maxX: int, maxY: int) -> bool:
            return all(corner.in_grid(maxX, maxY) for corner in self.corners())

    def complete_the_squares(ptA: Corner, ptB: Corner, maxX: int, maxY: int) -> list[Square]:
        # if ptA == ptB:
        #     return []
        # A->B = dx, dy
        # B->C = -dy, dx OR dy, -dx
        # C->D = -dx, -dy
        translation = (ptB.x-ptA.x, ptB.y-ptA.y)
        tBtoCA = (-1*translation[1], translation[0])
        tBtoCB = (translation[1], -1*translation[0])

        def is_tree(pt: Corner) -> bool:
            # bounds check first: a negative index would silently wrap around
            return pt.in_grid(maxX, maxY) and field[pt.y][pt.x] == '#'

        # keep each C paired with its own D by handling one rotation at a time
        squares: list[Square] = []
        for rotation in (tBtoCA, tBtoCB):
            ptC = ptB.translate(rotation)
            ptD = ptC.translate((-1*translation[0], -1*translation[1]))
            if is_tree(ptC) and is_tree(ptD):
                squares.append(Square(a=ptA, b=ptB, c=ptC, d=ptD))
        return squares

    # for every pair of trees
    # each square is rebuilt once from each of its 4 sides, with the corners in a
    # different order, so dedupe on the unordered set of corner coordinates
    found_squares: set[frozenset[tuple[int, int]]] = set()
    for i in range(len(trees)):
        for j in range(i+1, len(trees)):
            ptA = Corner(x=trees[i][1],y=trees[i][0])
            ptB = Corner(x=trees[j][1],y=trees[j][0])
            squares = complete_the_squares(ptA=ptA, ptB=ptB, maxX=len(field[0]),maxY=len(field))
            for s in squares:
                found_squares.add(frozenset((c.x, c.y) for c in s.corners()))

    log.debug("found %d squares: %s", len(found_squares), [sorted(s) for s in found_squares])
    return len(found_squares)

if __name__=="__main__":
    logging.basicConfig(
        level=logging.DEBUG if "--debug" in sys.argv else logging.INFO,
        format="%(levelname)s %(message)s",
    )
    print("Day 3 - square trees")
    for test in test_inputs:
        tree_pattern, square_count = test
        counted_squares = v3(tree_pattern)
        assert counted_squares == square_count, f"test {test_inputs.index(test)} fail: expected {square_count}, got {counted_squares}"

    with open(Path(__file__).with_name("input.txt"), 'r') as file:
        the_test = file.read()
        counted_squares = v3(the_test)
        print(f"counted: {counted_squares}")
