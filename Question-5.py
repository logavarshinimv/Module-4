dictionary = {'banana': 'yellow', 'apple': 'red', 'grape': 'purple', 'kiwi': 'green'}
print("Original dictionary:", dictionary)

sorted_by_keys = dict(sorted(dictionary.items()))
print("Sorted by keys:", sorted_by_keys)

sorted_by_values = dict(sorted(dictionary.items(), key=lambda item: item[1]))
print("Sorted by values:", sorted_by_values)
