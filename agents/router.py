import json

from config import planner_llm
from prompts.router_prompt import ROUTER_PROMPT


def router_node(state):

    prompt = ROUTER_PROMPT.format(
        query=state["query"]
    )

    response = planner_llm.invoke(
        prompt
    )

    print("\n===== ROUTER CONTENT =====")
    print(repr(response.content))

    print("\n===== ROUTER METADATA =====")
    print(response.response_metadata)

    try:

        data = json.loads(
            response.content.strip()
        )

        route = data.get(
            "route",
            "chat"
        )

        task = data.get(
            "task",
            "none"
        )

        print("\n===== ROUTER DECISION =====")
        print(f"route={route}, task={task}")

        return {
            "action": route,
            "task": task
        }

    except Exception as e:

        print("\n===== ROUTER ERROR =====")
        print(e)

        print("\n===== FALLBACK =====")
        print("Routing to chat")

        return {
            "action": "chat",
            "task": "none"
        }