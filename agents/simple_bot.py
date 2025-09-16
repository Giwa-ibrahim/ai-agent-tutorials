from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

class BotState(TypedDict):
    messages: List[HumanMessage]
    response: str
    
# define the process node
def process_node(state: BotState) -> BotState:
    # Initialize the model
    llm = ChatOpenAI(model="gpt-4o")
    
    # Send the messages to the model
    response = llm.invoke(state["messages"])
    
    print("AI Response:", response.content)
    
    return state 

# Build the graph
graph= StateGraph(BotState)
graph.add_node("process_node", process_node)
graph.add_edge(START, "process_node")
graph.add_edge("process_node", END)
agent= graph.compile()

# Test with a user input
#user_input= input("Enter your message: ")
# Add a while loop to keep the conversation going
while user_input != "exit":
    # Invoke the agent with the user input
    agent.invoke({"messages": [HumanMessage(content=user_input)]})
    user_input = input("Enter your message: ")