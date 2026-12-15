print('****************************************************************************************************')
print('decorator')
print('****************************************************************************************************')

def my_decorator(func):
  def wrapper():
      print("--- Before the function runs ---")
      func()
      print("--- After the function runs ---")
  return wrapper

@my_decorator
def say_hello():
  print("Hello!")

say_hello()


from functools import lru_cache

# caches arguments with return values
# will discard least recently used when maxsize is reached
# or grow as much as system memory will allow if set to None
@lru_cache(maxsize=None)
def fib(n): return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(50))
