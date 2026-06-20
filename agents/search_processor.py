from config import executor_llm


def search_processor_node(state):

    prompt = f"""
You are a research assistant.

Question:
{state["query"]}

Search Results:
{state["tool_result"]}

Instructions:
- Synthesize the information.
- Do NOT list websites.
- Do NOT say "according to search results".
- Give a concise answer.
- If the query asks for news, summarize the main developments.
- If the query asks for facts, provide the facts.

Answer:
"""

    response = executor_llm.invoke(
        prompt
    )

    print("\n===== SEARCH ANSWER =====")
    print(repr(response.content))

    return {
        "answer": response.content.strip()
    }