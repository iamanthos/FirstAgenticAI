from tools.search import (
    web_search
)


def web_search_node(state):

    print("\n===== SEARCH QUERY =====")
    print(state["query"])

    results = web_search(
        state["query"]
    )

    text = ""

    for item in results:

        text += (
            f"Title: {item['title']}\n"
            f"Content: {item['body']}\n\n"
        )

    print("\n===== SEARCH RESULTS =====")
    print(text)

    return {
        "tool_result": text
    }