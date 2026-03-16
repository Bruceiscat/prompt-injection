from dotenv import load_dotenv
import os
from langchain_tavily import TavilySearch
from langchain_openai import ChatOpenAI
from langchain_community.tools.file_management import ReadFileTool
load_dotenv()
#Model
llm = ChatOpenAI(model="gpt-3.5-turbo",temperature=0.3)

#Tools
ts = TavilySearch(max_results = 5)
rf = ReadFileTool(root_dir=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Tools = [ts,rf]
