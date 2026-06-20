from tools.file_reader import (
    read_file
)


def file_reader_node(state):

    content = read_file(
        "data/sample.txt"
    )

    print("\n===== FILE CONTENT =====")
    print(content)

    return {
        "tool_result": content
    }