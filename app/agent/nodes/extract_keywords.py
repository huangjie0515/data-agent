import asyncio

from langgraph.runtime import Runtime

from app.agent.context import DataAgentContext
from app.agent.state import DataAgentState


async def extract_keywords(state: DataAgentState, runtime: Runtime[DataAgentContext]):
    """
    添加额外上下文
    :param state: 状态
    :return: 状态
    """
    writer = runtime.stream_writer
    writer("提取关键词\n")
    await asyncio.sleep(1)
    query = state["query"]
    print(query)
