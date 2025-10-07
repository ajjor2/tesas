import subprocess
from langchain.tools import tool

@tool("run_pytest")
def run_pytest_tool(test_path: str = "tests/") -> str:
    """
    Runs pytest on the specified directory or file and returns the results.

    This tool uses the 'pytest' command-line tool to discover and run tests.
    It is essential for the QA agent to execute the tests it has written and
    verify the application's functionality.

    Args:
        test_path (str): The path to the directory or file containing the tests.
                         Defaults to the 'tests/' directory.

    Returns:
        str: A string containing the pytest output, or an error message if
             the tests fail to run.
    """
    try:
        # We expect playwright to be installed, which includes a browser setup.
        # The agent should generate tests that use playwright.
        # First, ensure browsers are installed for Playwright.
        install_process = subprocess.run(
            ["playwright", "install"],
            capture_output=True,
            text=True,
            check=True
        )
        print(install_process.stdout)

        # Now, run pytest
        result = subprocess.run(
            ["pytest", test_path],
            capture_output=True,
            text=True,
            check=False  # We set check=False because pytest returns a non-zero exit code on test failures
        )

        output = f"Exit Code: {result.returncode}\n"
        if result.stdout:
            output += f"--- STDOUT ---\n{result.stdout}\n"
        if result.stderr:
            output += f"--- STDERR ---\n{result.stderr}\n"

        return output

    except FileNotFoundError:
        return "Error: 'pytest' or 'playwright' command not found. Please ensure they are installed and in your PATH."
    except subprocess.CalledProcessError as e:
        return f"Error running pytest: {e}\nstderr:\n{e.stderr}"
    except Exception as e:
        return f"An unexpected error occurred during pytest execution: {e}"