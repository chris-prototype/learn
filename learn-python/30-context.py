# file is bound to the context manager; the context manager is an instance of open
#   open implements __enter__ returning the file object bound to file
#   open implements __exit__ closing the file when the block ends
# open can be thought of as a context manager factory and an instance of open is the context manager


with open("notes.md", "r") as file:
  content = file.read()


print(content)

# here we can see __enter__ and __exit__ defined in the context manager class Demo
class Demo:
    def __enter__(self): return self
    def __exit__(self, exc_type, exc, tb): pass

with Demo() as x: print(x is not Demo and isinstance(x, Demo))
