from typing import TypedDict

"""
数据代理状态
"""


class DataAgentState(TypedDict):
    query: str  # 用户查询
    error: str | None  # 错误校验sql出现的信息
