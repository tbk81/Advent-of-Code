# =================== PART 1 =================== #
"""
The waypoints appear in a repeating pattern of six colors:
red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).
The robot starts at a red waypoint. So, the first few waypoints look like this:

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
The robot has a program (your puzzle input) which tells it which color of waypoint
to go to next. The robot always goes to the very next waypoint of the indicated color.
So, if the robot were at a red waypoint, an instruction of o would cause it to travel
a distance of 1 (to the waypoint directly in front of it), while an instruction of r
would cause it to travel a distance of 6 before it found the next red waypoint.

Here are a few more examples:

A robot with program obbvb would travel a total distance of 16.
A robot with program roygbv would travel a total distance of 11.
A robot with program vbgyor would travel a total distance of 30.
A robot with program vvvvvv would travel a total distance of 35.
"""


from AoC_Tools.file_parse import txt_parse

# data = txt_parse("D02-input1.txt")
waypoints = 'roygbv'
way_dict = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
    }

test_data = 'obbvb'
# total = 0
# for l in test_data:
#     total += way_dict[l]
# print(total)

