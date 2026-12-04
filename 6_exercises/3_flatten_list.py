"""
Given: data = [[1, 2, 3], [4, 5], [6, 7, 8, 9], [10]]

Task: Convert this into a single flat list: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

Constraint: Use raw Python, no NumPy or itertools.
"""

data = [[1, 2, 3], [4, 5], [6, 7, 8, 9], [10]]

flattened_list = []
for item in data:
    for num in item:
        flattened_list.append(num)

print(flattened_list)
