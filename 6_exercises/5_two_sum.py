nums = [2,3,4,5]
target = 8
seen = {}

for index, num in enumerate(nums):
    complement = target - num
    if complement in seen:
        print([seen[complement], index])
    seen[num] = target
print([])

