from collections import Counter

with open("day_1/input.txt", "r") as input_file:
    raw_data = [line.strip() for line in input_file]

counted_supplies: Counter[str] = Counter(raw_data)

top_3_supplies: list[int] = [
    int(supply) for supply, _ in counted_supplies.most_common(3)
]
bottom_3_supplies: list[int] = [
    int(supply) for supply, _ in counted_supplies.most_common()[:-4:-1]
]

top_supplies_multiplied: int = 1
bottom_supplies_multiplied: int = 1

for supply in top_3_supplies:
    top_supplies_multiplied *= supply

for supply in bottom_3_supplies:
    bottom_supplies_multiplied *= supply

print(top_supplies_multiplied)
print(bottom_supplies_multiplied)
