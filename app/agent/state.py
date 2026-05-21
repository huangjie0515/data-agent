from typing import TypedDict

"""
数据代理状态
"""


class DataAgentState(TypedDict):
    error: str | None  # 错误校验sql出现的信息
