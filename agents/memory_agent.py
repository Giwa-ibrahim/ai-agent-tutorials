from typing import TypedDict, List, Union
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()


class BotState(TypedDict):
    messages: List[Union[HumanMessage, AIMessage]]
    response: str
    
# define the process node
def process_node(state: BotState) -> BotState:
    # Initialize the model
    llm = ChatOpenAI(model="gpt-4o")
    
    # Send the messages to the model
    response = llm.invoke(state["messages"])
    state["messages"].append(AIMessage(content= response.content))  # Append the AI response to the messages
    
    print("AI Response:", response.content)
    
    return state 

# Build the graph
graph= StateGraph(BotState)
graph.add_node("process_node", process_node)
graph.add_edge(START, "process_node")
graph.add_edge("process_node", END)
agent= graph.compile()


conversation_history = []
# Test with a user input
user_input= input("Enter your message: ")
# Add a while loop to keep the conversation going
while user_input.lower() != "exit":
    conversation_history.append(HumanMessage(content=user_input))
    # Invoke the agent with the user input
    result= agent.invoke({"messages": conversation_history})
    conversation_history= result["messages"]
    user_input = input("Enter your message: ")
    

# Store the Human and AI messages in a log file
with open("conversation_log.txt", "w") as file:
    file.write("Conversation Log:\n")
    for message in conversation_history:
        if isinstance(message, HumanMessage):
            file.write(f"You: {message.content}\n")
        elif isinstance(message, AIMessage):
            file.write(f"AI: {message.content}\n")
    file.write("\n--- Conversation End ---\n")

print("Conversation log saved to 'conversation_log.txt'.")