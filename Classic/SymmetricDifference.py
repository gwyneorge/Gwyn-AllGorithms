def difference(arr1, arr2):
    set1 = set(arr1)
    set2 = set(arr2)
    only_in_1 = [x for x in arr1 if x not in set2]
    only_in_2 = [x for x in arr2 if x not in set1]
    return only_in_1 + only_in_2




print(difference([1, 2, 3], [3, 4, 5]))
#should return [1, 2, 4, 5].
print(difference(["a", "b"], ["c", "b"]))
#should return ["a", "c"].
print(difference([1, "a", 2], [2, "b", "a"]))
#should return [1, "b"].
print(difference([1, 3, 5, 7, 9], [1, 2, 3, 4, 5, 6, 7, 8, 9]))
#should return [2, 4, 6, 8].