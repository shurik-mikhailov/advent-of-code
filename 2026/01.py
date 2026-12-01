from collections import Counter
from math import prod

from get_input_data import get_input_data


def part_one(input_data: str):
    ids = input_data.split()
    return prod(int(_id) for _id, _ in Counter(ids).most_common(3))


def part_two(input_data: str):
    ids = input_data.split()
    return prod(int(_id) for _id, _ in Counter(ids).most_common()[:-4:-1])


data = get_input_data(year=2026, task_number=1)
print(f'part one: {part_one(input_data=data)}')
print(f'part two: {part_two(input_data=data)}')
