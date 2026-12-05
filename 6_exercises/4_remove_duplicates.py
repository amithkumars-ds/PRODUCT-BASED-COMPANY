"""
Given: numbers = [4, 2, 7, 4, 8, 2, 9, 7, 1]

Expected output: [4, 2, 7, 8, 9, 1]

Constraints:
- Don't use set().
- Preserve the original order.
- Use raw Python.
"""

numbers = [4, 2, 7, 4, 8, 2, 9, 7, 1]
unique_numbers = []

for ref_index, ref in enumerate(numbers):
    if ref not in unique_numbers:
        unique_numbers.append(ref)



print(unique_numbers)


