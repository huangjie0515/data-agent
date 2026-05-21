import asyncio

from langgraph.runtime import Runtime

from app.agent.context import DataAgentContext
from app.agent.state import DataAgentState


async def generate_sql(state: DataAgentState, runtime: Runtime[DataAgentContext]):
    """
    添加额外上下文
    :param state: 状态
    :return: 状态
    """
    writer = runtime.stream_writer
    writer("生成SQL语句\n")
    await asyncio.sleep(1)
