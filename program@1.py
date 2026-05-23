# 1:Second Largest in Array
def second_largest(arr):
    largest = None
    secondLargest = None

    for num in arr:
        if largest is None or num > largest:
            secondLargest = largest
            largest = num
        elif num != largest and (secondLargest is None or num > secondLargest):
            secondLargest = num

    return secondLargest if secondLargest is not None else -1


print(second_largest([3, 1, 4, 1, 5, 9, 2, 6]))
print(second_largest([10, 10, 10]))
print(second_largest([5, 3]))
print(second_largest([-1, -2, -3]))