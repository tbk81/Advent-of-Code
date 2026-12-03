# =================== PART 1 =================== #
"""
The map is a grid where each position either contains a tree (#) or just ground (.).
Your job is to count the number of times that four trees occur exactly at the four
corners of a grid-aligned square.
For example, each of these small maps contains one square:

#...#
.....
.....
.....
#...#

#.###
.##.#
##.##
.#.#.
.##.#

These maps each contain two squares:

#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

This map contains 5 squares (four small and one large):

#.#.#
.....
#.#.#
.....
#.#.#

"""
from AoC_Tools.file_parse import txt_parse

# grid = [line.strip() for line in txt_parse("D03-input1.txt")]
#
# rows = len(grid)
# cols = len(grid[0])
#
# count = 0
# for r in range(rows):
#     for c in range(cols):
#         for s in range(1, min(rows - r, cols - c)):
#             if grid[r][c] == grid[r][c+s] == grid[r+s][c] == grid[r+s][c+s] == "#":
#                 count += 1
#
# print(count)

# =================== PART 2 =================== #
"""
As you're finishing your analysis, one of the Elves points out that the local afforestation protocols don't actually require that the trees be planted in a grid-aligned way. The resulting squares might be rotated!

Your job is once again to count squares, but now, you'll need to include squares at any rotation. For example, these maps each contain one square:

#...#
.....
.....
.....
#...#
.#...
....#
.....
#....
...#.
..#..
.....
#...#
.....
..#..
....#..
.......
#......
.......
......#
.......
..#....
These maps each contain 6 squares (four small squares, a medium square, and a large square):

#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
This map contains 5 squares:

#.###
.##.#
##.##
.#.#.
.##.#
This map contains 196 squares:

#######
#######
#######
#######
#######
#######
#######
"""
grid = [line.strip() for line in txt_parse("D03-input2.txt")]

trees = {(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"}

count = 0
for r1, c1 in trees:
    for r2, c2 in trees:
        dr, dc = r2 - r1, c2 - c1
        if dr >= 0 and dc > 0:
            if (r1 + dc, c1 - dr) in trees and (r2 + dc, c2 - dr) in trees:
                count += 1

print(count)
