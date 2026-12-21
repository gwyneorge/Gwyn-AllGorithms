def purge_most_frequent(arr):
    val_map = {}
    for item in arr:
        val_map[item] = val_map.get(item, 0) + 1

    max_val = max(val_map.values())
    top_set = {k for k, v in val_map.items() if v == max_val}

    return [item for item in arr if item not in top_set]

print(purge_most_frequent([1, 2, 2, 3]))
# should return [1, 3].
print(purge_most_frequent(["a", "b", "d", "b", "c", "d", "c", "d", "c", "d"]))
# should return ["a", "b", "b", "c", "c", "c"].
print(purge_most_frequent(["red", "blue", "green", "red", "blue", "green", "blue"]))
# should return ["red", "green", "red", "green"].
print(purge_most_frequent([5, 5, 5, 5]))
# should return [].
print(purge_most_frequent([10, 12, 7, 3, 7, 7, 12, 12]))
# should return [10, 3].


