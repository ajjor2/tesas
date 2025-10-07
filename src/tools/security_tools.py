import subprocess
from langchain.tools import tool

@tool("run_bandit_scan")
def run_bandit_scan(directory: str = ".") -> str:
    """
    Runs a Bandit security scan on the specified directory and returns the results.

    This tool uses the 'bandit' command-line tool to perform static security
    analysis on a Python codebase. It's essential for the security analyst agent
    to identify potential vulnerabilities.

    Args:
        directory (str): The path to the directory to scan. Defaults to the
                         current directory.

    Returns:
        str: A JSON string containing the Bandit scan results, or an error
             message if the scan fails.
    """
    try:
        # The -r flag tells bandit to recurse into subdirectories.
        # The -f json flag formats the output as JSON for easier parsing by the agent.
        result = subprocess.run(
            ["bandit", "-r", directory, "-f", "json"],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
    except FileNotFoundError:
        return "Error: 'bandit' command not found. Please ensure Bandit is installed and in your PATH."
    except subprocess.CalledProcessError as e:
        # Bandit exits with a non-zero status code if it finds issues, which
        # CalledProcessError interprets as an error. We should return the output
        # regardless, as it contains the valuable vulnerability report.
        if e.stdout:
            return f"Bandit found issues:\n{e.stdout}"
        return f"Error running Bandit scan: {e}\nstderr:\n{e.stderr}"
    except Exception as e:
        return f"An unexpected error occurred during the Bandit scan: {e}"