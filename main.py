from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI 
from pydantic import BaseModel, Field
from langchain_tavily import TavilySearch
load_dotenv()

class source(BaseModel):
    """Scheme for a source used by the agent"""
    url:str=Field(description="the URL of the source")

class AgentResponse(BaseModel):
    """Scheme for agent response with answer and sources"""
    answer:str=Field(description="The agent's answer to the query")
    sources: list[source]=Field(default_factory=list,description="List of sources used to generate the answer")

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
    return "Weather of Tokyo is sunny"

llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
tools=[TavilySearch()]
agent=create_agent(model=llm,tools=tools,response_format=AgentResponse)
def main():
    print("HELLO!, from langchain course")
    result=agent.invoke({"messages":HumanMessage(content="Search for 3 job posting for an AI engineer using Langchain in India")})
    print(result["messages"][-1].content)
if __name__ == "__main__":
    main()
    
