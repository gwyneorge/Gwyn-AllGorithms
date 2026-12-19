def pairwise(arr, target):

    hits = []
    for index,pair in enumerate(arr):
        for index2, pair2 in enumerate(arr):
            if index == index2:
                continue
            elif index > index2:
                continue
            if pair + pair2 == target:
                hits.append(index)
                hits.append(index2)

    return sum(hits)


# Given an array of integers and a target number,
# find all pairs of elements in the array whose values add up to the target and return the sum of their indices.

print(pairwise([2, 3, 4, 6, 8], 10))
# should return 9.
print(pairwise([4, 1, 5, 2, 6, 3], 7))
# should return 15.
print(pairwise([-30, -15, 5, 10, 15, -5, 20, -40], -20))
# should return 22.
print(pairwise([7, 9, 13, 19, 21, 6, 3, 1, 4, 8, 12, 22], 24))
# should return 10.