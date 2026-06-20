from typing import TypedDict


class AgentState(TypedDict, total=False):

    query: str

    action: str

    task: str

    tool_input: str

    tool_result: str

    answer: str