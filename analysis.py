# analysis.py
# This file is used for Task 4 — undoing commits

def summarise(numbers):
    if not numbers:
        return "No numbers provided"

    return {
        "count":   len(numbers),
        "total":   sum(numbers),
        "average": round(sum(numbers) / len(numbers), 2),
        "maximum": max(numbers),
        "minimum": min(numbers),
        "range":   max(numbers) - min(numbers),
    }


if __name__ == "__main__":
    scores = [78, 92, 55, 88, 71, 63, 95, 49, 84, 76]

    result = summarise(scores)

    print("Student Score Analysis")
    print(f"Count:   {result['count']}")
    print(f"Total:   {result['total']}")
    print(f"Average: {result['average']}")
    print(f"Max:     {result['maximum']}")
    print(f"Min:     {result['minimum']}")
    print(f"Range:   {result['range']}")
