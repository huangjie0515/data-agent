import asyncio
import os
from openai import AsyncOpenAI

embedding_client_v2 = AsyncOpenAI(
    # 各地域的API Key不同。获取API Key：https://help.aliyun.com/zh/model-studio/get-api-key
    api_key=os.getenv("aliQwen-api"),
    # 以下是北京地域base-url，如果使用新加坡地域的模型，需要将base_url替换为：https://dashscope-intl.aliyuncs.com/compatible-mode/v1
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)


async def get_embedding(text: str):
    resp = await embedding_client_v2.embeddings.create(
        model="text-embedding-v4",
        input=[text],
        # 将向量维度设置为 256
    )
    return resp.data[0].embedding

async def get_embedding_document(text: str):
    resp = await embedding_client_v2.embeddings.create(
        model="text-embedding-v4",
        input=[text],
        # 将向量维度设置为 256
    )
    return resp.data[0].embedding


if __name__ == '__main__':
    embedding = asyncio.run(get_embedding("What is deep learning?"))
    print(embedding[:3])
