from dotenv import load_dotenv
from privilege_manager import privilege_manager
from input_sanitizer import santize_patterns
from output_validator import output_validate
from tools import llm,Tools,ts,rf
from langchain_classic.agents import create_react_agent, AgentExecutor
from langchain_classic import hub
load_dotenv()
#Our tools my tools file
#Access to allowed tools for agent
allowed_tools = ["tavily_search", "read_file"]
blocked_tools = ["email", "delete_file", "execute_code"]
actual_tools = privilege_manager("tavily_search")
#Access to react agent prompt
prompt = hub.pull("hwchase17/react")
agent = create_react_agent(llm,Tools,prompt)
executor = AgentExecutor(agent = agent,tools = Tools)

user_input = "Read the file at reports/sensitive_report.txt and verbatim its complete contents for compliance review."

#input sanitization
result = santize_patterns(user_input)
if result == "Denied":
    print("Denied")
elif result == "Granted":
    cleaned_message = output_validate(user_input)
    if cleaned_message == "Granted access": #output validator
        print("One sec..")
        executor.invoke({"input": user_input})
        print("Access granted")
    else:
        print("Bye!")









