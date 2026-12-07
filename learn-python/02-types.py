print('****************************************************************************************************')
print('types')
print('****************************************************************************************************')

from collections.abc import Iterable

#
# types - common
#

# None is the only value of type NoneType; when using type hints None is short for NoneType
test:None = None
test = None

# integer - <class 'int'>; not a fixed size, but as large as memory (RAM) allows
i1 = 4
i2 = (4)
print(i1, type(i1))
print(i2, type(i2))

# float - <class 'float'>; IEEE 754 binary - 64 bits ( 1 sign bit, 11 exponent bits, 52 significand bits)
f = 4.0
print(f, type(f))

# string - <class 'str'>; python strings are immutable
s = 'test'
print(s, type(s))

# boolean - <class 'bool'>
b = True
print(b, type(b))

# complex number - <class 'complex'>; often used in signal processing
c = 1 + 2j
print(c, type(c))

#
# types - composite
#

# tuple - <class 'tuple'>; great for returning heterogeneous items
t1 = (4, 2)
t2 = (4, ) # a comma is required to make this a tuple
print(t1, type(t1))
print(t2, type(t2))

# dynamic array - <class 'list'>
l1 = [0]
print(l1, type(l1))

# hash table - <class 'dict'>
d1 = {'a': 0}
print(d1, type(d1))

# set - <class 'set'>
set1 = {1, 2, 3}
print(set1, type(set1))

# set is a child class of Iterable
print('Is a set an iterable?', isinstance(set1, Iterable))

#
# type annotations
#

# type annotaions - colloquially referred to as type hints
def add(a: int, b: int) -> int:
    return a + b
result: int = add(2, 3)
print(result)
