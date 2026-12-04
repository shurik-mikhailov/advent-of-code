from get_input_data import get_input_data


def min_period(barcode: str) -> int:
    known = [(i, ch) for i, ch in enumerate(barcode) if ch != "?"]
    for p in range(1, len(barcode) + 1):
        seen = {}
        ok = True
        for i, ch in known:
            r = i % p
            if seen.setdefault(r, ch) != ch:
                ok = False
                break
        if ok:
            return p


def part_one(input_data: str):
    return sum(min_period(line) for line in input_data.split())


def part_two(input_data: str):
    return min_period("".join(input_data.split()))


data = get_input_data(year=2026, task_number=4)
print(f"part one: {part_one(input_data=data)}")
print(f"part two: {part_two(input_data=data)}")
