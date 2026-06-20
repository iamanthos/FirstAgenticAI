from config import executor_llm


def chat_node(state):

    prompt = f"""
You are a concise assistant.

Rules:
- Maximum 2 sentences
- No bullet points
- No markdown
- Answer directly

Question:
{state["query"]}
"""

    response = executor_llm.invoke(
        prompt
    )

    print("\n===== CHAT CONTENT =====")
    print(repr(response.content))

    return {
        "answer": response.content.strip()
        if response.content
        else "Unable to generate response."
    }