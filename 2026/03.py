from get_input_data import get_input_data


def part_one(input_data: str):
    rows = [
        sum(1 << c for c, ch in enumerate(l) if ch == '#')
        for l in input_data.split()
    ]
    total = 0
    for i in range(len(rows)):
        for d in range(1, len(rows) - i):
            mask = rows[i] & rows[i + d]
            total += (mask & (mask >> d)).bit_count()
    return total


def part_two(input_data: str):
    lines = input_data.split()
    trees = {
        (x, y)
        for x, line in enumerate(lines)
        for y, ch in enumerate(line)
        if ch == '#'
    }
    size = max(len(lines), len(lines[0]))
    total = 0
    for x, y in trees:
        for a in range(1, size):
            for b in range(size - a):
                if (x + a, y + b) not in trees:
                    continue
                if (x - b, y + a) not in trees:
                    continue
                if (x + a - b, y + b + a) in trees:
                    total += 1
    return total


data = get_input_data(year=2026, task_number=3)
print(f'part one: {part_one(input_data=data)}')
print(f'part two: {part_two(input_data=data)}')
