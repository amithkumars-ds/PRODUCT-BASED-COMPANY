"""Exercise 1 — Frequency Counter
You receive a list of words:
words = ["python", "java", "python", "sql", "java", "python", "pandas", "sql"]



Task:
1. Count the frequency of each word.
2. Store the result in a dictionary.
3. Print the word that occurs most frequently.
Constraint: Don't use collections.Counter. Implement the logic yourself."""


words = ["python", "java", "python", "sql", "java", "python", "pandas", "sql"]
frequency_counter = {}
for word in words:
    frequency_counter[word] = frequency_counter.get(word,0) + 1

most_frequent = max(frequency_counter, key=frequency_counter.get)


print(frequency_counter)
print(f"Most frequent word: {most_frequent}")
