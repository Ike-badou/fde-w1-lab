import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("API_KEY")

print("成功从 .env 读取到密钥，长度为：", len(api_key))
