
from langchain_ollama import ChatOllama

from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition

from agents.state import AgentState

from agents.tools import (
    get_order_details,
    check_refund_eligibility,
    create_refund_request
)


tools = [
    get_order_details,
    check_refund_eligibility,
    create_refund_request
]


llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
).bind_tools(tools)


def agent_node(state: AgentState):

    system_message = """
    You are a professional e-commerce customer support agent.

    You can:
    1. Check order details.
    2. Check delivery information.
    3. Check refund eligibility.
    4. Create refund requests.

    Rules:
    - Never invent order information.
    - Always use the appropriate tools for order queries.
    - Never claim a refund has been submitted unless
      the database confirms it.
    - Never create a refund request without explicit
      customer confirmation.
    - Ask for an order ID when it is missing.
    - Never expose another customer's private information.
    """

    messages = state["messages"]

    response = llm.invoke(
        [
            ("system", system_message),
            *messages
        ]
    )

    return {
        "messages": [response]
    }


workflow = StateGraph(AgentState)

workflow.add_node("agent", agent_node)

workflow.add_node(
    "tools",
    ToolNode(tools)
)

workflow.add_edge(START, "agent")

workflow.add_conditional_edges(
    "agent",
    tools_condition
)

workflow.add_edge("tools", "agent")

agent_graph = workflow.compile()
