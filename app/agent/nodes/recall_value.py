from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langgraph.runtime import Runtime
from app.core.log import logger
from app.agent.context import DataAgentContext
from app.agent.llm import llm
from app.agent.state import DataAgentState
from app.entities.value_info import ValueInfo
from app.prompt.prompt_loader import load
from app.repositories.es.value_es_repository import ValueESRepository


async def recall_value(state: DataAgentState, runtime: Runtime[DataAgentContext]):
    """
    添加额外上下文
    :param state: 状态
    :return: 状态
    """
    writer = runtime.stream_writer
    writer({"type": "progress", "step": "召回值", "status": "running"})

    keywords = state["keywords"]
    value_es_repository: ValueESRepository = runtime.context["value_es_repository"]
    query = state["query"]
    prompt = PromptTemplate(template=load("extend_keywords_for_value_recall"), input_variables=["query"])

    parser = JsonOutputParser()
    chain = prompt | llm | parser

    result = await chain.ainvoke({"query": query})
    keywords = list(set(keywords + result))
    logger.info(f"----------------召回值关键词: {keywords}")

    # 从es中检索指标信息
    value_info_map: dict[str, ValueInfo] = {}
    for keyword in keywords:
        # 向量检索
        metric_current_infos: list[ValueInfo] = await value_es_repository.search(keyword)
        logger.info(f"----------------召回值关键词:{keyword} 检索到的指标信息: {metric_current_infos}")
        for metric_info in metric_current_infos:
            if metric_info.id not in value_info_map:
                value_info_map[metric_info.id] = metric_info

    retrieved_values: list[ValueInfo] = list(value_info_map.values())
    writer({"type": "progress", "step": "召回值", "status": "success"})
    logger.info(f"召回值: {retrieved_values}")

    return {"retrieved_values": retrieved_values}
