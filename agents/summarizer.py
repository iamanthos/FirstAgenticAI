from config import executor_llm


def summarizer_node(state):

    content = state["tool_result"]

    prompt = f"""
Summarize the following text in 2-3 sentences.

Text:
{content}
"""

    response = executor_llm.invoke(
        prompt
    )

    print("\n===== SUMMARY CONTENT =====")
    print(repr(response.content))

    print("\n===== SUMMARY METADATA =====")
    print(response.response_metadata)

    summary = response.content.strip()

    if not summary:
        summary = "Unable to generate summary."

    return {
        "answer": summary
    }