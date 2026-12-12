# part 1

# seed = "vnjqwtdb"
# start = 1683
# length = 16

# n = 1
# while len(seed) <= start + length:
#     if n == 1:
#         letters = seed[n-1:n]
#     else:
#         letters = seed[n-1:2*n-1]
#     newletters = ""
#     for letter in letters:
#         newletters = letter + newletters

#     seed += newletters

#     n += 1

# # print(seed)
# print(seed[start-1: start+length-1])


# part 2

from bisect import bisect_left

def solve_part2(seed: str, start: int, length: int) -> str:
    lengths = [len(seed)]
    n = 1
    while lengths[-1] < start + length - 1:
        lengths.append(lengths[-1] + n)
        n += 1

    def get_char_at(idx: int) -> str:
        while idx > len(seed):
            step = bisect_left(lengths, idx)
            k = idx - lengths[step - 1]
            idx = 2 * step - k
        return seed[idx - 1]

    return "".join(get_char_at(i) for i in range(start, start + length))

seed = "vnjqwtdb"
start = 1683
length = 16
print(solve_part2(seed, start + 100000000000000, length))