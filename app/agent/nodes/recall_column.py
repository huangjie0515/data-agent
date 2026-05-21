import asyncio

from langgraph.runtime import Runtime
from app.core.log import logger
from app.agent.context import DataAgentContext
from app.agent.state import DataAgentState


async def recall_column(state: DataAgentState, runtime: Runtime[DataAgentContext]):
    """
    添加额外上下文
    :param state: 状态
    :return: 状态
    """
    writer = runtime.stream_writer
    writer("召回列\n")

    keywords = state["keywords"]
    logger.info(f"召回列: {keywords}")
    column_qdrant_repository = runtime["column_qdrant_repository"]
