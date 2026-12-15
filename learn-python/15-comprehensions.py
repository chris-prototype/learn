print('****************************************************************************************************')
print('comprehensions')
print('****************************************************************************************************')

# this is a nested list comprehension; equivalent of an embedded for loop that creates a list
# outer loop is - 'for row in matrix'; inner loop is - 'for number in row'
matrix = [[0,1], [2,3]]
flat_list = [number for row in matrix for number in row]
print(flat_list) # prints [0, 1, 2, 3]

# number is the output expression
# there are 2 for clauses that act as a nested loop
# add an if filter later
