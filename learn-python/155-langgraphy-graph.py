# python libraries
from typing import TypedDict

# external libraries
from langgraph.graph import StateGraph, END


# here we define the types for the keys of the Factory State Dictionary
class FactoryState(TypedDict):
    ticket_id: str
  
# StateGraph is a langgraph class
# StateGraph is a class and FactoryState is passed into it
# ty give a false positive here as it expects a Factory State instance and not 
#  a FactoryState ( Type (python focus) or Schema (langraph focus) )
builder = StateGraph(FactoryState)
