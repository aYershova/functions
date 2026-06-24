def analyze_branches(goal, *data):
    count = 0
    revenue = sum(data)
    for i in data:
        if i>=goal:
            count += 1
        return [count, revenue]

print(analyze_branches(50000, 45000, 52000, 60000, 30000))

