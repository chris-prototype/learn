print('****************************************************************************************************')
print('hashmap')
print('****************************************************************************************************')

# create
map1 = {
    'name': 'Chris',
    'age': 49,
    'hair': 'brown'
}

# read - Joe
print(map1['name'])

# update
map1['city'] = 'Austin'

# check key - True
print('age' in map1)

# iterate
for key, value in map1.items():
    print(key, value)
