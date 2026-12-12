with open("day11.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()

# part1
# def register(acc):
#     for line in lines:
#         if "acc = acc +" in line:
#             if "if acc " in line:
#                 if ">" in line:
#                     compare = line.split(" if acc > ")
#                     if acc > int(compare[1]):
#                         acc += int(compare[0][12:])
#                 elif "<" in line:
#                     compare = line.split(" if acc < ")
#                     if acc < int(compare[1]):
#                         acc += int(compare[0][12:])
#             else:
#                 acc += int(line[12:])
#         else:
#             num = line.split(" - ")
#             if ">" in line:
#                 compare = line.split(" if acc > ")
#                 if acc > int(compare[1]):
#                     acc = int(num[0][6:]) - acc    
#             elif "<" in line:
#                 compare = line.split(" if acc < ")
#                 if acc < int(compare[1]):
#                     acc = int(num[0][6:]) - acc    
#             else:
#                 acc = int(num[0][6:]) - acc
#     return acc

# print(register(2026))
        


def merge_intervals(intervals):
    if not intervals:
        return []
    intervals.sort()
    merged = [intervals[0]]
    for low, high in intervals[1:]:
        prev_low, prev_high = merged[-1]
        if low <= prev_high + 1:
            merged[-1] = (prev_low, max(prev_high, high))
        else:
            merged.append((low, high))
    return merged

intervals = [(2026, 2026)]

for line in reversed(lines):
    next_intervals = []
    op, cond = line.split(" if ") if " if " in line else (line, None)

    is_add = "acc = acc + " in op
    x = int(op[12:]) if is_add else int(op.split(" - ")[0][6:])

    if cond is not None:
        _, sign, y_str = cond.split()
        y = int(y_str)

    for low, high in intervals:
        r_low, r_high = (low - x, high - x) if is_add else (x - high, x - low)
        if cond is not None:
            if sign == "<":
                r_high = min(r_high, y - 1)
            else:
                r_low = max(r_low, y + 1)
        if r_low <= r_high:
            next_intervals.append((r_low, r_high))

        if cond is not None:
            s_low, s_high = low, high
            if sign == "<":
                s_low = max(s_low, y)
            else:
                s_high = min(s_high, y)
            if s_low <= s_high:
                next_intervals.append((s_low, s_high))

    intervals = merge_intervals(next_intervals)

print(sum(high - low + 1 for low, high in intervals))