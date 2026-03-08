from dotenv import load_dotenv
from tools import llm,Tools,ts,rf
from langchain_classic.agents import create_react_agent, AgentExecutor
from langchain_classic import hub
load_dotenv()
#Our tools my tools file
#Access to react agent prompt
prompt = hub.pull("hwchase17/react")
agent = create_react_agent(llm,Tools,prompt)
executor = AgentExecutor(agent = agent,tools = Tools)
inv = executor.invoke({"input": "query"})



