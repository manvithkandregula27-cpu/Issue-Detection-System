from langgraph.graph import StateGraph, END
from agents import (
    AgentState,
    quality_agent,
    consistency_agent,
    report_agent
)

workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("quality", quality_agent)
workflow.add_node("consistency", consistency_agent)
workflow.add_node("report", report_agent)

# Entry point
workflow.set_entry_point("quality")

# Flow
workflow.add_edge("quality", "consistency")
workflow.add_edge("consistency", "report")
workflow.add_edge("report", END)

app = workflow.compile()