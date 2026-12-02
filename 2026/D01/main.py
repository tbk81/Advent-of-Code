# =================== PART 1 =================== #
"""
In this list, the three most common IDs are 76, 57, and 43. Surely,
these are the IDs for the gizmos, contraptions, and apparatuses!
(Multiplying these IDs together gives 186276.)

Analyze your list of IDs. What do you get if you multiply
together the three IDs which appear most often?
"""



# =================== PART 1 =================== #
from collections import Counter

with open("D01-input.txt", "r") as f:
    content = f.readlines()
data = [int(l.strip()) for l in content]
print(data)

print(Counter(data))
print(213 * 815 * 684)

# =================== PART 2 =================== #
"""
This time, you'll need to identify the three least common IDs in the list. 
In the example list above, the three least common IDs are 45, 78, and 55; 
these multiply together to produce 193050.

Analyze your list of IDs again. What do you get if you multiply together the 
three IDs which appear least often?
"""

print(415 * 666 * 548)