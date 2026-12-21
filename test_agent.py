
from langchain_core.messages import HumanMessage

from agents.graph import agent_graph


questions = [
    "Where is my order 1001?",
    "Check the refund eligibility of order 1002."
]


for question in questions:

    result = agent_graph.invoke({
        "messages": [
            HumanMessage(content=question)
        ]
    })

    print("\nCUSTOMER:", question)

    print(
        "\nAGENT:",
        result["messages"][-1].content
    )
 