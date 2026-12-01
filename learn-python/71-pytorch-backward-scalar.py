print('****************************************************************************************************')
print('PYTORCH - BACKWARD - SCALAR')
print('****************************************************************************************************')

import torch

x = torch.tensor(2.0, requires_grad=True)
y = x**2 + 3*x + 1
# dy/dx = 2*x + 3

# walks backward through the computation graph applying the chain rule
y.backward()

# when x is 2 the slope is 7
print('dy/dx =', x.grad)

# reset x.grad
# trailing _ is a convention for in place mutations
x.grad.zero_()

# prints 0.
print('dy/dx =', x.grad)
