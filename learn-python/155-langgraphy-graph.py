# python libraries
from typing import TypedDict

# external libraries
from langgraph.graph import StateGraph, END


# here we define the types for the keys of the Factory State Dictionary
class FactoryState(TypedDict):
    ticket_id: str


# Node Defenitions
async def pm_agent(state: FactoryState) -> FactoryState:
    return state

async def gate_1(state: FactoryState) -> FactoryState:
  return state


# StateGraph is a langgraph class and FactoryState is passed into it
# ty give a false positive here as it expects a Factory State instance and not 
#  a FactoryState ( Type (python focus) or Schema (langraph focus) )
builder = StateGraph(FactoryState)


# Nodes
builder.add_node("pm_agent", pm_agent)
builder.add_node("gate_1", gate_1)


# Edges
builder.set_entry_point("pm_agent")
builder.add_edge("pm_agent", "gate_1")
builder.add_edge("gate_1", END)


# Graph
graph = builder.compile()
