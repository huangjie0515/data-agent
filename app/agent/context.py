from typing import TypedDict

from langchain_openai import OpenAIEmbeddings

from app.repositories.es.value_es_repository import ValueESRepository
from app.repositories.mysql.dw.dw_mysql_repository import DWMySQLRepository
from app.repositories.mysql.meta.meta_mysql_repository import MetaMySQLRepository
from app.repositories.qdrant.column_qdrant_repository import ColumnQdrantRepository
from app.repositories.qdrant.metric_qdrant_repository import MetricQdrantRepository


class DataAgentContext(TypedDict):
    column_qdrant_repository: ColumnQdrantRepository
    metric_qdrant_repository: MetricQdrantRepository
    embedding_client: OpenAIEmbeddings | None
    value_es_repository: ValueESRepository | None
    meta_mysql_repository: MetaMySQLRepository | None
    dw_mysql_repository: DWMySQLRepository | None
