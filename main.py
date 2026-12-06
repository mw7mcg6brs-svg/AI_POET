#pip install python-dotenv
#pip install langchain-openai

from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
chat_model = ChatOpenAI()

result = chat_model.invoke("안녕")
print(result.content)
