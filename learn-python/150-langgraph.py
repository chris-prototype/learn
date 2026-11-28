# python libraries
from contextlib import asynccontextmanager

# external libraries
from fastapi import FastAPI
from langgraph.checkpoint.sqlite.aio import AsyncSqliteSaver

# user libraries


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with AsyncSqliteSaver.from_conn_string("factory.db") as checkpointer:
        builder = build_graph()
        pipeline.graph = builder.compile(checkpointer=checkpointer)
        logger.info("Factory orchestrator started, graph compiled with SQLite checkpointer")
        yield