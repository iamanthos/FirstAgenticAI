from langgraph.graph import (
    StateGraph,
    END
)

from state.agent_state import (
    AgentState
)

from agents.router import (
    router_node
)

from agents.chat import (
    chat_node
)

from agents.file_reader import (
    file_reader_node
)

from agents.document_processor import (
    document_processor_node
)

from agents.web_search import (
    web_search_node
)

from agents.search_processor import (
    search_processor_node
)

from tools.calculator import (
    calculator
)


import re

def calculator_node(state):

    expression = re.sub(
        r"[^0-9+\-*/().]",
        "",
        state["query"]
    )

    print("\n===== CALCULATOR EXPRESSION =====")
    print(expression)

    result = calculator(
        expression
    )

    return {
        "answer": f"The result is {result}"
    }


def route_decision(state):

    return state["action"]


builder = StateGraph(
    AgentState
)

# ======================
# Nodes
# ======================

builder.add_node(
    "router",
    router_node
)

builder.add_node(
    "calculator",
    calculator_node
)

builder.add_node(
    "chat",
    chat_node
)

builder.add_node(
    "file_reader",
    file_reader_node
)

builder.add_node(
    "document_processor",
    document_processor_node
)

builder.add_node(
    "web_search",
    web_search_node
)

builder.add_node(
    "search_processor",
    search_processor_node
)

# ======================
# Entry Point
# ======================

builder.set_entry_point(
    "router"
)

# ======================
# Conditional Routing
# ======================

builder.add_conditional_edges(
    "router",
    route_decision,
    {
        "calculator": "calculator",
        "chat": "chat",
        "file_reader": "file_reader",
        "web_search": "web_search"
    }
)

# ======================
# Calculator Flow
# ======================

builder.add_edge(
    "calculator",
    END
)

# ======================
# Chat Flow
# ======================

builder.add_edge(
    "chat",
    END
)

# ======================
# Document Flow
# ======================

builder.add_edge(
    "file_reader",
    "document_processor"
)

builder.add_edge(
    "document_processor",
    END
)

# ======================
# Search Flow
# ======================

builder.add_edge(
    "web_search",
    "search_processor"
)

builder.add_edge(
    "search_processor",
    END
)

graph = builder.compile()