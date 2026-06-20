from langgraph.graph import StateGraph
from langgraph.graph import END

from state.agent_state import AgentState

from agents.planner import planner_node
from agents.answer import answer_node

from tools.calculator import calculator


def calculator_node(state):

    print("\n===== CALCULATOR INPUT =====")
    print(state["tool_input"])

    result = calculator(
        state["tool_input"]
    )

    print("\n===== CALCULATOR RESULT =====")
    print(result)

    return {
        "tool_result": result
    }

def build_graph():

    builder = StateGraph(
        AgentState
    )

    builder.add_node(
        "planner",
        planner_node
    )

    builder.add_node(
        "calculator",
        calculator_node
    )

    builder.add_node(
        "answer",
        answer_node
    )

    builder.set_entry_point(
        "planner"
    )

    builder.add_edge(
        "planner",
        "calculator"
    )

    builder.add_edge(
        "calculator",
        "answer"
    )

    builder.add_edge(
        "answer",
        END
    )

    return builder.compile()