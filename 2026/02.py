from collections import Counter

from get_input_data import get_input_data

COLORS = "roygbv"


def distance(pos: int, target: int) -> int:
    return (target - pos) % 6 or 6


def part_one(input_data: str):
    pos = 0
    total = 0
    for color in input_data.strip():
        target = COLORS.index(color)
        total += distance(pos, target)
        pos = target
    return total


def part_two(input_data: str):
    counts = Counter(COLORS.index(c) for c in input_data.strip())
    pos = 0
    total = 0
    while counts:
        target = max(counts, key=lambda t: distance(pos, t))
        count = counts.pop(target)
        total += distance(pos, target) + (count - 1) * 6
        pos = target
    return total


data = get_input_data(year=2026, task_number=2)
print(f'part one: {part_one(input_data=data)}')
print(f'part two: {part_two(input_data=data)}')
