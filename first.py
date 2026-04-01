import os 
from dotenv import load_dotenv
load_dotenv()
hf = os.getenv("HF_TOKEN")

# print(hf)
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import WikipediaQueryRun
# from langchain_openai import ChatOpenAI

from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage

endpoint = HuggingFaceEndpoint(repo_id='openai/gpt-oss-20b')
llm = ChatHuggingFace(llm=endpoint)

api_wrapper = WikipediaAPIWrapper(top_k_results=1, doc_content_chars_max=100)
wiki_tool = WikipediaQueryRun(api_wrapper=api_wrapper)
wiki_tool.run({"query": "AI Agents"})

tools = [wiki_tool]
llm_with_tools = llm.bind_tools([wiki_tool])

result = llm_with_tools.invoke("hello world")

print(result.content)

res = llm_with_tools.invoke("who invented internet ?")
print(res.content)

agent_executor = create_react_agent(llm, tools)
response = agent_executor.invoke({"messages": [HumanMessage(content="Hi!")]})
print(response)

# endpoint = HuggingFaceEndpoint(repo_id='openai/gpt-oss-20b')
# llm = ChatHuggingFace(llm=endpoint)

# resp = llm.invoke("what is the capital of france")

# print(resp.content)