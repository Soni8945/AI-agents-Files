import os 
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
# from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage


load_dotenv()
hf = os.getenv("HF_TOKEN")

# print(hf)

endpoint = HuggingFaceEndpoint(repo_id='openai/gpt-oss-20b')
llm = ChatHuggingFace(llm=endpoint)

def subtract(a: int, b: int) -> int:
    "subteact the second number from the first and return the results"
    return a - b

def add(a: int, b: int) -> int:
    "add the two numbers and return the results"
    return a + b

agent1 = create_react_agent(
    llm,
    tools=[add, subtract],
    name="MathAgent",
    prompt="You are a helpful assistant that can perform basic math operations like addition and subtraction. " \
"You can use the provided tools to perform these operations. When you receive a query, analyze it to determine " \
"which operations are needed, and then use the appropriate tools to compute the answer. Finally, provide the answer" \
" in a clear and concise manner.")

agent2 = create_react_agent(
    llm,
    tools=[],
    name="InfoAgent",
    prompt="You are a helpful assistant that" \
    " can provide information that is explicity gien in the query. \
    DO not attempt to inter or generate information that is not directly\
    provided in the query."
)
super_agent = create_react_agent(
    llm,
    tools=[],
    name="SupervisorAgent",
    prompt="You are a supervisor agent that oversees the operations of two specialized agents: MathAgent and InfoAgent. Route queries to the appropriate agent."
)

query = "find out the  population of paris + 1000 and then subtract 2000 from the result"
app = super_agent
resp = app.invoke({"messages": [HumanMessage(content=query)]})
print(resp['messages'][-1].content)