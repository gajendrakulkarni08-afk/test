# 4: sum pairs
def sum_pairs(arr, target):
    seen = set()
    pairs = set()
    for num in arr:
        complement = target - num
        if complement in seen:
            pair = tuple(sorted((num, complement)))
            pairs.add(pair)
        seen.add(num)
    return [list(pair) for pair in pairs]
print(sum_pairs([1, 2, 3, 4, 5], 5))
print(sum_pairs([2, 7, 11, 15], 9))
print(sum_pairs([1, 1, 2, 3], 4))
print(sum_pairs([3, 3, 3], 6))
print(sum_pairs([1, 2, 3], 10))