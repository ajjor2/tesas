from langchain.tools import tool

@tool("write_file")
def write_file_tool(filename: str, content: str) -> str:
    """
    Writes the given content to a file.

    This tool allows an agent to create or overwrite a file with specified content.
    It's essential for the developer agent to save its work.

    Args:
        filename (str): The name of the file to write to, including its path.
        content (str): The content to write into the file.

    Returns:
        str: A message confirming that the file has been written successfully.
    """
    try:
        with open(filename, 'w') as f:
            f.write(content)
        return f"Successfully wrote to {filename}."
    except Exception as e:
        return f"Error writing to file {filename}: {e}"