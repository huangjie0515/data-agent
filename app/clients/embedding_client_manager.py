import asyncio

from langchain_openai import OpenAIEmbeddings

from app.conf.app_config import EmbeddingConfig, app_config


class EmbeddingClientManager:
    def __init__(self, config: EmbeddingConfig):
        self.client: OpenAIEmbeddings | None = None
        self.config = config

    def _get_url(self):
        return f"http://{self.config.host}:{self.config.port}"

    def init(self):
        self.client = OpenAIEmbeddings(base_url="http://localhost:8081", api_key="none")


embedding_client_manager = EmbeddingClientManager(app_config.embedding)
embedding_client_manager.init()

if __name__ == '__main__':
    embedding_client_manager.init()
    client = embedding_client_manager.client


    async def test():
        text = "What is deep learning?"
        query_result = await client.aembed_query(text)
        print(query_result[:3])


    asyncio.run(test())
