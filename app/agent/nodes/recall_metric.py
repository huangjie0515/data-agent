import asyncio

from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langgraph.runtime import Runtime
from app.core.log import logger
from app.agent.context import DataAgentContext
from app.agent.llm import llm
from app.agent.state import DataAgentState
from app.clients.embedding_client_managerV2 import get_embedding
from app.entities.metric_info import MetricInfo
from app.prompt.prompt_loader import load


async def recall_metric(state: DataAgentState, runtime: Runtime[DataAgentContext]):
    """
    添加额外上下文
    :param state: 状态
    :return: 状态
    """
    """ 
    writer = runtime.stream_writer
    writer({"type": "progress", "step": "召回指标", "status": "running"})

    keywords = state["keywords"]
    metric_qdrant_repository = runtime.context["metric_qdrant_repository"]
    query = state["query"]
    prompt = PromptTemplate(template=load("extend_keywords_for_metric_recall"), input_variables=["query"])

    parser = JsonOutputParser()
    chain = prompt | llm | parser

    result = await chain.ainvoke({"query": query})
    keywords = list(set(keywords + result))

    # 从qdrant中检索指标信息
    metric_info_map: dict[str, MetricInfo] = {}
    for keyword in keywords:
        # 对keywords进行向量化 embedding
        embedding = await get_embedding(keyword)
        # 向量检索
        metric_current_infos: list[MetricInfo] = await metric_qdrant_repository.search(embedding, score_threshold=0.6,
                                                                                       limit=10)
        for metric_info in metric_current_infos:
            if metric_info.id not in metric_info_map:
                metric_info_map[metric_info.id] = metric_info

        retrieved_metrics: list[MetricInfo] = list(metric_info_map.values())
        writer({"type": "progress", "step": "召回指标", "status": "success"})
        logger.info(f"召回指标: {list(metric_info_map.keys())}")

        return {"retrieved_metrics": retrieved_metrics}
"""
