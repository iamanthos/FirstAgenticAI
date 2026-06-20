from config import executor_llm


def document_processor_node(state):

    task = state["task"]

    content = state["tool_result"]

    if task == "summarize":

        prompt = f"""
Summarize the document in 2-3 sentences.

Document:
{content}
"""

    elif task == "key_points":

        prompt = f"""
Extract the key points from the document.

Document:
{content}
"""

    elif task == "explain":

        prompt = f"""
Explain the document in simple language.

Document:
{content}
"""

    else:

        prompt = f"""
Explain this document:

{content}
"""

    response = executor_llm.invoke(
        prompt
    )

    print("\n===== DOCUMENT PROCESSOR =====")
    print(repr(response.content))

    return {
        "answer": response.content.strip()
    }