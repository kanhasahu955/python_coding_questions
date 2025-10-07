def flat_list(li):
    flat = []
    for item in li:
        if isinstance(item,list):
            flat.extend(flat_list(item))
        else:
            flat.append(item)
    return flat

print(flat_list([1,2,[3,4,[5,6,[8]]]]))

def flatten_json(nested_json, parent_key='', sep='_'):
    items = {}
    for k, v in nested_json.items():
        new_key = parent_key + sep + k if parent_key else k
        if isinstance(v, dict):
            items.update(flatten_json(v, new_key, sep=sep))
        elif isinstance(v, list):
            for i, item in enumerate(v):
                if isinstance(item, dict):
                    items.update(flatten_json(item, f'{new_key}{sep}{i}', sep=sep))
                else:
                    items[f'{new_key}{sep}{i}'] = item
        else:
            items[new_key] = v
    return items

# Example usage
data = {
    'a': 1,
    'b': {'x': 2, 'y': {'z': 3}},
    'c': {'m': 4}
}
flattened = flatten_json(data)
print(flattened)
