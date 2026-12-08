"""Public workforce-scale example using fictional data only.
Actual ARISE and CivicPulse data are not published here.
"""
from collections import Counter

fictional_a = [1, 2, 3, 4, 5, None, 4, 3, 2, 4]
fictional_b = [2, 3, 4, 4, None, 5, 1, 3, 3, 2]

def summarize(values):
    valid = [v for v in values if type(v) is int and 1 <= v <= 5]
    if not valid:
        return {"valid": 0, "high_percent": None, "counts": {}}
    return {
        "valid": len(valid),
        "high_percent": round(100 * sum(v >= 4 for v in valid) / len(valid), 1),
        "counts": dict(sorted(Counter(valid).items())),
    }

for name, values in (("Fictional A", fictional_a), ("Fictional B", fictional_b)):
    print(name, summarize(values))
print("Illustrative numbers only; not findings from the real surveys.")
