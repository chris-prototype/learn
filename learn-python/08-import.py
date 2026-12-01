print('****************************************************************************************************')
print('import')
print('****************************************************************************************************')

# import entire file
import orchestrator.state as state

# import single item
from orchestrator.state import FactoryState as Foo

print(Foo)


import module

result = module.add(1, 1)
print(result)

result = module.subtract(2, 1)
print(result)

result = module._multiply(2, 2)
print(result)
