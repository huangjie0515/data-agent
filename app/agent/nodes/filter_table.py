import asyncio
import yaml
from app.core.log import logger
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from langgraph.runtime import Runtime

from app.agent.context import DataAgentContext
from app.agent.llm import llm
from app.agent.state import DataAgentState, TableInfoState, MetricInfoState
from app.prompt.prompt_loader import load


async def filter_table(state: DataAgentState, runtime: Runtime[DataAgentContext]):
    """
    添加额外上下文
    :param state: 状态
    :return: 状态
    """
    writer = runtime.stream_writer
    writer("筛选表\n")
    table_infos: list[TableInfoState] = state["table_infos"]
    metric_infos: list[MetricInfoState] = state["metric_infos"]

    keywords = state["keywords"]
    column_qdrant_repository = runtime.context["column_qdrant_repository"]
    query = state["query"]
    prompt = PromptTemplate(template=load("filter_table_info"), input_variables=["query", "table_infos"])

    parser = JsonOutputParser()
    chain = prompt | llm | parser

    print(yaml.safe_dump(table_infos, encoding="utf-8", sort_keys=False))
    result = await chain.ainvoke(
        {"query": query, "table_infos": yaml.dump(table_infos, allow_unicode=True, sort_keys=False)})

    filtered_table_infos: list[TableInfoState] = []
    for table_info in table_infos:
        if table_info["name"] in result:
            table_info["columns"] = [column_info for column_info in table_info["columns"] if
                                     column_info["name"] in result[table_info["name"]]]
            filtered_table_infos.append(table_info)
    logger.info(f"筛选表结果filter_table::{[filter_table_info["name"] for filter_table_info in filtered_table_infos]}")
    return {"table_infos": filtered_table_infos}
