from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langgraph.runtime import Runtime

from app.agent.context import DataAgentContext
from app.agent.llm import llm
from app.agent.state import DataAgentState
from app.clients.embedding_client_managerV2 import get_embedding
from app.core.log import logger
from app.entities.column_info import ColumnInfo
from app.prompt.prompt_loader import load


async def recall_column(state: DataAgentState, runtime: Runtime[DataAgentContext]):
    """
    添加额外上下文
    :param state: 状态
    :return: 状态
    """
    writer = runtime.stream_writer
    writer({"type": "progress", "step": "召回字段", "status": "running"})

    keywords = state["keywords"]
    column_qdrant_repository = runtime.context["column_qdrant_repository"]
    query = state["query"]
    prompt = PromptTemplate(template=load("extend_keywords_for_column_recall"), input_variables=["query"])

    parser = JsonOutputParser()
    chain = prompt | llm | parser

    result = await chain.ainvoke({"query": query})
    keywords = list(set(keywords + result))

    # 从qdrant中检索字段信息
    column_info_map: dict[str, ColumnInfo] = {}
    for keyword in keywords:
        # 对keywords进行向量化 embedding
        embedding = await get_embedding(keyword)
        # 向量检索
        column_current_infos: list[ColumnInfo] = await column_qdrant_repository.search(embedding, score_threshold=0.6,
                                                                                       limit=10)
        for column_info in column_current_infos:
            if column_info.id not in column_info_map:
                column_info_map[column_info.id] = column_info

        retrieved_columns: list[ColumnInfo] = list(column_info_map.values())
        writer({"type": "progress", "step": "召回字段", "status": "success"})
        logger.info(f"召回列: {list(column_info_map.keys())}")

        return {"retrieved_columns": retrieved_columns}
