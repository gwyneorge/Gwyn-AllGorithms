"""
Inventory Update

Given a 2D array representing the inventory of your store,
and another 2D array representing a shipment you have received,
return your updated inventory.

    Each element in the arrays will have the format: [quantity, "item"], where quantity is an integer and "item" is a string.
    Update items in the inventory by adding the quantity of any matching items from the shipment.
    If a received item does not exist in the current inventory, add it as a new entry to the end of the inventory.
    Return inventory in the order it was given with new items at the end in the order they appear in the shipment.

For example, given an inventory of [[2, "apples"], [5, "bananas"]] and a shipment of [[1, "apples"], [3, "bananas"]], return [[3, "apples"], [8, "bananas"]].

Tldr:
input 2 arrays of arrays: inventory and shipment
return the merged array of arrays
returned array must be ordered.
order must be updated inventory + new items in shipment in the order they appear

all arrays follow the same structure: array: [[quantity: int, "item": string], ...n]

"""

def update_inventory(inventory:list[list], shipment:list[list])->list[list]:
    new_inventory = []
    index_to_remove = None
    for item in inventory:
        for index,item2 in enumerate(shipment):
            if item[1] == item2[1]:
                new_inventory.append([item[0] + item2[0], item[1]])
                index_to_remove = index

        if index_to_remove is not None:
            del shipment[index_to_remove]
            index_to_remove = None
        else:
            new_inventory.append([item[0], item[1]])

    new_inventory.extend(shipment)

    return new_inventory

print(update_inventory([[2, "apples"], [5, "bananas"]], [[1, "apples"], [3, "bananas"]]))
# should return [[3, "apples"], [8, "bananas"]].
print(update_inventory([[2, "apples"], [5, "bananas"]], [[1, "apples"], [3, "bananas"], [4, "oranges"]]))
# should return [[3, "apples"], [8, "bananas"], [4, "oranges"]].
print(update_inventory([], [[10, "apples"], [30, "bananas"], [20, "oranges"]]))
# should return [[10, "apples"], [30, "bananas"], [20, "oranges"]].
print(update_inventory([[0, "Bowling Ball"], [0, "Dirty Socks"], [0, "Hair Pin"], [0, "Microphone"]], [[1, "Hair Pin"], [1, "Half-Eaten Apple"], [1, "Bowling Ball"], [1, "Toothpaste"]]))
# should return [[1, "Bowling Ball"], [0, "Dirty Socks"], [1, "Hair Pin"], [0, "Microphone"], [1, "Half-Eaten Apple"], [1, "Toothpaste"]].