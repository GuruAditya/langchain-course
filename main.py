from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI 
from tavily import TavilyClient
load_dotenv()

tavily=TavilyClient()
@tool
def search(query: str)->str:
    """
    A tool that searches over the internet
    Args:
        query:The query to search for 
    Returns:
        the search result  
    """
    print(f"Searching for {query}")
    return tavily.search(query=query)

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
tools=[search]
agent=create_agent(model=llm,tools=tools)
def main():
    print("HELLO!, from langchain course")
    result=agent.invoke({"messages":HumanMessage(content="what is the temperature of Tokyo")})
    print(result["messages"][-1].content)
if __name__ == "__main__":
    main()
    
