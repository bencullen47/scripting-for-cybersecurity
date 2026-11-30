import csv

def department_counts(path):
    counts = {}
    with open(path, "r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            d = row["department"]
            counts[d] = counts.get(d, 0) + 1
    return counts


print(department_counts("staff.csv"))

# Output:
# {'IT': 3, 'Finance': 2, 'HR': 1, 'Security': 2}
