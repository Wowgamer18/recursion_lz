def permutations(items):
    if len(items) <= 1:
        return [items]
    res = []
    for i in range(len(items)):
        first = items[i]
        rest = items[:i] + items[i + 1:]
        for p in permutations(rest):
            res.append([first] + p)
    return res
nums = list(map(int, input("Введите числа через пробел: ").split()))
for p in permutations(nums):
    print(p)