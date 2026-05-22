import asyncio

from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_core.prompts import PromptTemplate
from app.clients.embedding_client_managerV2 import get_embedding
from app.entities.column_info import ColumnInfo

from app.prompt.prompt_loader import load
from langgraph.runtime import Runtime
from app.core.log import logger
from app.agent.context import DataAgentContext
from app.agent.state import DataAgentState
from app.agent.llm import llm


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
    column_qdrant_repository = runtime.context["column_qdrant_repository"]
    query = state["query"]
    prompt = PromptTemplate(template=load("extend_keywords_for_column_recall"), input_variables=["query"])

    parser = JsonOutputParser()
    chain = prompt | llm | parser

    result = await chain.ainvoke({"query": query})
    keywords = list(set(keywords + result))

    # 从qdrant中检索字段信息
    for keyword in keywords:
        # 对keywords进行向量化 embedding
        embedding = await get_embedding(keyword)
        results: list[ColumnInfo] = await column_qdrant_repository.search(embedding)
        print(f"最终结果:{results}")
