import re


def planner_node(state):

    query = state["query"].strip()

    print("\n===== USER QUERY =====")
    print(query)

    math_pattern = r"^[0-9\+\-\*\/\(\)\.\s]+$"

    if re.match(math_pattern, query):

        print("\n===== ROUTE =====")
        print("calculator")

        return {
            "action": "calculator",
            "tool_input": query
        }

    print("\n===== ROUTE =====")
    print("chat")

    return {
        "action": "chat",
        "tool_input": ""
    }