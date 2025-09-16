# Agentic AI Project

This repository contains various implementations of AI agents using LangChain, LangGraph, and OpenAI models. The project demonstrates different patterns for building autonomous agents, from simple sequential workflows to more complex looping and reactive systems.

## Project Structure

```
.
├── .env                  # Environment variables (not tracked by git)
├── .gitignore            # Git ignore file
├── agent_building.ipynb  # Main notebook with LangGraph agent examples
├── agent_with_langsmith.ipynb # Examples using LangSmith for tracing
├── requirements.txt      # Python dependencies
└── agents/               # Agent implementations
    ├── conversation_log.txt  # Sample conversation history
    ├── memory_agent.py       # Agent with conversation memory
    ├── react_agent.py        # ReAct pattern agent implementation
    └── simple_bot.py         # Basic conversational agent
```

## Getting Started

### Prerequisites

- Python 3.10+
- OpenAI API key
- LangSmith API key (for tracing)

### Installation

1. Clone the repository
2. Create a virtual environment:
   ```
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Create a `.env` file with your API keys:
   ```
   OPENAI_API_KEY=your_openai_api_key
   LANGSMITH_API_KEY=your_langsmith_api_key
   LANGSMITH_PROJECT=your_project_name
   LANGSMITH_ENDPOINT=https://api.smith.langchain.com
   LANGCHAIN_TRACING_V2=true
   ```

## Agent Types

### Simple Bot
A basic conversational agent that uses an LLM to respond to user queries.

### Memory Agent
An agent that maintains conversation history to provide contextual responses.

### ReAct Agent
An implementation of the Reasoning + Acting pattern, allowing the agent to use tools and reason about its actions.

### LangGraph Agents
The `agent_building.ipynb` notebook contains several examples of agents built with LangGraph:

1. **Simple Personalised Agent**: Demonstrates basic state management
2. **Multiple Inputs Graph**: Shows how to handle various input types
3. **Sequential Graph**: Creates a multi-step processing pipeline
4. **Conditional Graph**: Implements decision-making with conditional logic
5. **Looping Graph**: Shows how to create agents that repeat actions

## LangSmith Integration

The `agent_with_langsmith.ipynb` notebook demonstrates how to:

- Trace agent execution with LangSmith
- Create a RAG (Retrieval Augmented Generation) pipeline
- Log and evaluate agent performance

## Example Usage

See the Jupyter notebooks for interactive examples of each agent type.


## Acknowledgments

- LangChain for the core framework
- LangGraph for the agent orchestration capabilities
- OpenAI for the underlying language models