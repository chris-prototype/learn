print('****************************************************************************************************')
print('types')
print('****************************************************************************************************')

from collections.abc import Iterable

#
# types - common
#

# None is the only value of type NoneType
# When using type hints None is short for NoneType
test:None = None
test = 1


# an integer - <class 'int'>
# both are integers
i1 = 4
i2 = (4)
print(i1, type(i1))
print(i2, type(i2))

# a float - <class 'float'>
f = 4.0
print(f, type(f))

# a string - <class 'str'>
s = 'test'
print(s, type(s))

# an boolean - <class 'bool'>
b = True
print(b, type(b))

# a complex number - <class 'complex'>
c = 1 + 2j
print(c, type(c))

#
# types - composite
#

# a tuple - <class 'tuple'>,
t1 = (4, 2)

# a comma is required to make this a tuple
t2 = (4, )
print(t1, type(t1))
print(t2, type(t2))

# a dynamic array - <class 'list'>
l1 = [0]
print(l1, type(l1))

# a hash table - <class 'dict'>
d1 = {'a': 0}
print(d1, type(d1))

# a set - <class 'set'>
set1 = {1, 2, 3}
print(set1, type(set1))

# set along with many others is a child class of Iterable
print('Is a set an iterable?', isinstance(set1, Iterable))

#
# type annotations
#

# type annotaions - colloquially referred to as type hints
def add(a: int, b: int) -> int:
    return a + b
result: int = add(2, 3)
print(result)
