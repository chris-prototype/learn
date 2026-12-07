# file is the context manager
#   it implements __enter__ returning the file object bound to file
#   it implements __exit__ closing the file when the block ends
# open is known as the context manager factory
#   because calling it creates and returns a context manager


with open("notes.md", "r") as file:
  content = file.read()


print(content)