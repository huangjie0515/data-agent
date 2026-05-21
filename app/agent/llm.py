from langchain.chat_models import init_chat_model

from app.core.log import logger
from app.conf.app_config import app_config
import os

llm = init_chat_model(
    model="qwen-plus",
    model_provider="openai",
    api_key=os.getenv("aliQwen-api"),
    temperature=0.0,
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

if __name__ == '__main__':
    response = llm.invoke("你好")
    print(response.content)
