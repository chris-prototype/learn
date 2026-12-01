# python libraries
from typing import TypedDict

# external libraries
from langgraph.graph import StateGraph, END

# here we define the types for the keys of the FactoryState passed into StateGraph
class FactoryState(TypedDict):
    ticket_id: str

# StateGraph is a langgraph class and FactoryState is passed into it
builder = StateGraph(FactoryState)


# Node Defenitions
async def pm_agent(state: FactoryState) -> FactoryState:
    return state

async def gate_1(state: FactoryState) -> FactoryState:
  return state


# Nodes
builder.add_node("pm_agent", pm_agent)
builder.add_node("gate_1", gate_1)


# Edges
builder.set_entry_point("pm_agent")
builder.add_edge("pm_agent", "gate_1")
builder.add_edge("gate_1", END)


# Graph
graph = builder.compile()
