"""
Given: numbers = [12, 45, 7, 89, 34, 89, 56, 23]

Find the second-largest distinct number.

Expected output: 56

Constraint: Don't use sort(), sorted(), or max().
"""

numbers = [12, 45, 7, 89, 34, 89, 56, 23]

unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

sorted_array = unique_numbers.copy()

i = 0
while i < len(unique_numbers) - 1:
    if sorted_array[i] > sorted_array[i+1]:
        sorted_array[i], sorted_array[i+1] = sorted_array[i+1], sorted_array[i]
        i = -1
    i += 1

print(f"Second largest value: {sorted_array[-2]}")


"""
Exercise 5 follow-up: Can you find the second-largest distinct number in a single
pass through the original list, without creating another list?
"""

for great in numbers:
    for second_great in numbers:
        if great < second_great:
            great, second_great = second_great, great

print(numbers)
