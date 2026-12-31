"""
This is where we connect all nodes.
"""
from langgraph.graph import StateGraph, START, END

from app.graph.state import CustomerSupportState
from app.graph.nodes import (
    supervisor_node,
    order_agent_node,
    knowledge_agent_node,
    complaint_agent_node,
    refund_agent_node,
    final_response_node
)

def route_to_agent(state: CustomerSupportState) -> str:
    return state["selected_agent"]

def build_workflow():

    graph = StateGraph(CustomerSupportState)

    graph.add_node("supervisor", supervisor_node)
    graph.add_node("order_agent", order_agent_node)
    graph.add_node("knowledge_agent", knowledge_agent_node)
    graph.add_node("complaint_agent", complaint_agent_node)
    graph.add_node("refund_agent", refund_agent_node)
    graph.add_node("final_response", final_response_node)

    graph.add_edge(START, "supervisor")

    graph.add_conditional_edges(
        "supervisor",
        route_to_agent,
        {
            "order_agent": "order_agent",
            "knowledge_agent": "knowledge_agent",
            "complaint_agent": "complaint_agent",
            "refund_agent": "refund_agent",
            "end": END
        }
    )

    graph.add_edge("order_agent", "final_response")
    graph.add_edge("knowledge_agent", "final_response")
    graph.add_edge("complaint_agent", "final_response")
    graph.add_edge("refund_agent", "final_response")

    graph.add_edge("final_response", END)

    return graph.compile()

workflow = build_workflow()
