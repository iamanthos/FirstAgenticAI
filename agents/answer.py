def answer_node(state):

    if state["action"] == "calculator":

        return {
            "answer": f"The result is {state['tool_result']}"
        }

    return {
        "answer": "No answer generated."
    }