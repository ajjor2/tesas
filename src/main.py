import os
import yaml
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
from langchain_openai import ChatOpenAI

from tools.file_tools import write_file_tool
from tools.testing_tools import run_pytest_tool
from tools.security_tools import run_bandit_scan

# Load environment variables from .env file
load_dotenv()

# --- Configuration Loading ---
def load_yaml_config(filepath):
    """Loads a YAML file and returns its content."""
    with open(filepath, 'r') as file:
        return yaml.safe_load(file)

# Load agent and prompt configurations
agents_config = load_yaml_config("../config/agents.yaml")
prompts_config = load_yaml_config("../config/prompts.yaml")

# --- LLM and Tool Initialization ---

# Set up the LLM, configured to use OpenRouter.ai with the 'auto' model.
# This model automatically routes requests to the best-suited model for the task.
# Your .env file must have OPENROUTER_API_KEY set.
default_llm = ChatOpenAI(
    model="openrouter/auto",
    openai_api_base="https://openrouter.ai/api/v1",
    openai_api_key=os.getenv("OPENROUTER_API_KEY"),
)

# Initialize all tools for the crew
tools = [write_file_tool, run_pytest_tool, run_bandit_scan]

# --- Agent and Task Instantiation ---

def create_agent(agent_data):
    """Creates a CrewAI agent from a dictionary of data."""
    return Agent(
        role=agent_data['role'],
        goal=agent_data['goal'],
        backstory=agent_data['backstory'],
        llm=default_llm,
        tools=tools,
        allow_delegation=agent_data.get('allow_delegation', False),
        verbose=True
    )

def create_task(task_data, agent):
    """Creates a CrewAI task from a dictionary of data."""
    return Task(
        description=task_data['description'],
        expected_output=task_data['expected_output'],
        agent=agent
    )

# Instantiate all agents for the full workflow
project_manager = create_agent(agents_config['project_manager'])
developer = create_agent(agents_config['developer'])
qa_tester = create_agent(agents_config['qa_tester'])
security_analyst = create_agent(agents_config['security_analyst'])
code_reviewer = create_agent(agents_config['code_reviewer'])

# Instantiate all tasks for the full workflow
spec_task = create_task(prompts_config['spec_task'], project_manager)
code_task = create_task(prompts_config['code_task'], developer)
test_task = create_task(prompts_config['test_task'], qa_tester)
security_task = create_task(prompts_config['security_task'], security_analyst)
review_task = create_task(prompts_config['review_task'], code_reviewer)

# --- Crew Assembly and Execution ---

def main():
    """
    Main function to assemble the crew and kick off the development process.
    """
    print("Welcome to AI Symphony!")
    print("-------------------------")

    # Get user prompt
    user_prompt = input("Please enter the high-level goal for the AI crew: \n> ")

    # Inject the user's prompt into the initial task
    spec_task.description = spec_task.description.format(user_prompt=user_prompt)

    # Assemble the full crew in the correct sequence
    ai_crew = Crew(
        agents=[project_manager, developer, qa_tester, security_analyst, code_reviewer],
        tasks=[spec_task, code_task, test_task, security_task, review_task],
        process=Process.sequential,
        verbose=2
    )

    # Kick off the crew's work
    print("\nOrchestrating the AI crew...")
    result = ai_crew.kickoff()

    print("\n--- AI Symphony Finished ---")
    print("Final Result:")
    print(result)
    print("--------------------------")

if __name__ == "__main__":
    main()