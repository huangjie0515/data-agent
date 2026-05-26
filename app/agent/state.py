from typing import TypedDict

from app.entities.column_info import ColumnInfo
from app.entities.metric_info import MetricInfo
from app.entities.value_info import ValueInfo


class ColumnInfoState(TypedDict):
    name: str
    type: str
    role: str
    examples: list
    description: str
    alias: list[str]


class TableInfoState(TypedDict):
    name: str
    role: str
    description: str
    columns: list[ColumnInfoState]


class MetricInfoState(TypedDict):
    name: str
    description: str
    relevant_columns: list[str]
    alias: list[str]


class DateInfoState(TypedDict):
    date: str
    weekday: str
    quarter: str


class DBInfoState(TypedDict):
    dialect: str
    version: str


"""
数据代理状态
"""


class DataAgentState(TypedDict):
    query: str  # 用户查询
    keywords: list[str]  # 提取的关键词
    retrieved_columns: list[ColumnInfo]  # 召回的列信息
    retrieved_metrics: list[MetricInfo]  # 召回的值信息
    retrieved_values: list[ValueInfo]  # 召回的值信息

    table_infos: list[TableInfoState]  # 表信息状态
    metric_infos: list[MetricInfoState]  # 指标信息状态
    dates: list[DateInfoState]  # 日期信息状态
    db_info: DBInfoState  # 数据库信息状态
    columns: list[ColumnInfoState]  # 字段信息状态
    error: str | None  # 错误校验sql出现的信息
