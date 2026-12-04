"""
You receive a list of employee records:
employees = [{"name": "Alice", "department": "Engineering"}, 
            {"name": "Bob", "department": "HR"},    
            {"name": "Charlie", "department": "Engineering"},    
            {"name": "David", "department": "Finance"},    
            {"name": "Eve", "department": "HR"},    
            {"name": "Frank", "department": "Engineering"}]


Task: Group employees by department.

Expected output:
{"Engineering": ["Alice", "Charlie", "Frank"], "HR": ["Bob", "Eve"], "Finance": ["David"]}


Constraints:
- Use a regular dictionary.
- No defaultdict or external libraries.
- Don't hardcode department names.
"""

employees = [{"name": "Alice", "department": "Engineering"}, 
             {"name": "Bob", "department": "HR"},    
             {"name": "Charlie", "department": "Engineering"},    
             {"name": "David", "department": "Finance"},    
             {"name": "Eve", "department": "HR"},    
             {"name": "Frank", "department": "Engineering"}]

result = {}

for employee in employees:
    department = employee["department"]
    name = employee["name"]

    if department not in result:
        result[department] = []
    result[department].append(name)

print(result)
