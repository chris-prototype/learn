# monkeypatch requires no import but pytest must be installed

def get_greeting():
    return "Hello"

def another_greeting():
    return "Howdy Ho"


# temporarily replace get_greeting with another_greeting
# pytest looks for test_
def test_greeting(monkeypatch):

  # replacement is scoped to this function
  monkeypatch.setattr(__name__, "get_greeting", another_greeting)
  assert get_greeting() == "Howdy Ho"
