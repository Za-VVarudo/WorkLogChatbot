from langchain.agents import create_agent
from langgraph.graph import StateGraph, END, START, MessagesState
from langchain_openai import ChatOpenAI
from models.responses.work_log_response import WorkLogResponse
from prompts import SYSTEM_PROMPT
from tools.task_tools import get_tasks

class WorkLogAgent():
    def __init__(self, llm_client: ChatOpenAI):
        
        self.agent = create_agent(
            model=llm_client,
            tools=[get_tasks],
            response_format=WorkLogResponse,
            system_prompt=SYSTEM_PROMPT
        )
 
        graph = StateGraph(MessagesState)
        graph.add_node("llm_node", self._llm_node)
        graph.add_node("handle_tool_call", self._handle_tool_calls)
        graph.add_edge(START, "llm_node")
 
        graph.add_edge("handle_tool_call", "llm_node")
        graph.add_conditional_edges("llm_node", self._should_continue)
        self.graph = graph.compile()

    def invoke(self, initial_state: MessagesState) -> MessagesState:
        state = self.graph.invoke(initial_state)
        return state
    
    def llm_node(self, state: MessagesState) -> MessagesState:
        response = self.agent.invoke(state["messages"])
        return {"messages": [response]}
    
