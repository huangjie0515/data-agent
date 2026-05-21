from typing import TypedDict

"""
数据代理状态
"""


class DataAgentState(TypedDict):
    query: str  # 用户查询
    keywords: list[str]  # 提取的关键词
    error: str | None  # 错误校验sql出现的信息
