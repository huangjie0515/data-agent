from typing import TypedDict

from app.entities.column_info import ColumnInfo
from app.entities.metric_info import MetricInfo

"""
数据代理状态
"""


class DataAgentState(TypedDict):
    query: str  # 用户查询
    keywords: list[str]  # 提取的关键词
    retrieved_columns: list[ColumnInfo]  # 召回的列信息
    retrieved_metrics: list[MetricInfo]  # 召回的指标信息
    error: str | None  # 错误校验sql出现的信息
