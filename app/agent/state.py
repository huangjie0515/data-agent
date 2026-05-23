from typing import TypedDict

from app.entities.column_info import ColumnInfo
from app.entities.metric_info import MetricInfo
from app.entities.value_info import ValueInfo

"""
数据代理状态
"""


class DataAgentState(TypedDict):
    query: str  # 用户查询
    keywords: list[str]  # 提取的关键词
    retrieved_columns: list[ColumnInfo]  # 召回的列信息
    retrieved_metrics: list[MetricInfo]  # 召回的值信息
    retrieved_values: list[ValueInfo]  # 召回的值信息
    error: str | None  # 错误校验sql出现的信息
