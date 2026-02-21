# Topic: File Handling (TXT, CSV, JSON)
import csv
import json

# TXT
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Hello\n")
with open("notes.txt", "r", encoding="utf-8") as f:
    print(f.read())

# CSV
rows = [{"name": "Alice", "age": 25}, {"name": "Bob", "age": 30}]
with open("people.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "age"])
    writer.writeheader()
    writer.writerows(rows)
with open("people.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    data = list(reader)

# JSON
obj = {"a": 1, "b": [2, 3]}
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(obj, f)
with open("data.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
