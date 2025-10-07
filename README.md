# AI Symphony

**Transforming Prompts into Production-Ready Code**

AI Symphony is a sophisticated, self-contained system that automates the entire software development lifecycle. It takes a high-level user prompt (e.g., "build a simple greeting card app") and orchestrates a team of specialized AI agents to generate a complete, ready-to-merge GitHub pull request.

The user acts as the architect, providing the initial vision and guiding the AI crew. The system handles the rest: clarifying requirements, writing code, creating tests, performing security scans, and conducting code reviews.

## ✨ Features

- **🤖 Multi-Agent Workflow:** Utilizes a crew of AI agents (Project Manager, Developer, QA, Security, Reviewer) orchestrated by **CrewAI**.
- **📝 Configuration-Driven:** Agents and tasks are defined in simple YAML files (`agents.yaml`, `prompts.yaml`), allowing for easy customization and expansion without changing the core logic.
- **❓ Interactive Specification:** The Project Manager agent acts as a "sparring partner," asking clarifying questions to refine vague prompts into concrete development plans.
- **🐳 Containerized & Reproducible:** The entire system runs within Docker, ensuring a consistent and reliable execution environment across any machine.
- **🛠️ Extensible Tooling:** Agents are equipped with tools, such as file system access, which can be easily extended to support more complex operations.

## 🚀 Getting Started

### Prerequisites

- Docker and Docker Compose
- Python 3.13+
- An API key from an LLM provider (e.g., OpenAI, Groq, Anthropic)

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/ai-symphony.git
cd ai-symphony
```

### 2. Configure Environment Variables

Copy the example environment file and add your OpenRouter API key. You can get a free key from [OpenRouter.ai](https://openrouter.ai/).

```bash
cp .env.example .env
```

Edit the new `.env` file to add your key:

```
# .env
# Your API key for OpenRouter
OPENROUTER_API_KEY="your-openrouter-api-key"

# You can optionally specify a model to use from the OpenRouter list
# MODEL_NAME="google/gemini-flash-1.5"
```

### 3. Build and Run the System

Use Docker Compose to build the image and run the application. The `src` directory is mounted, so you can edit the code, prompts, or agent configurations on the fly.

```bash
docker-compose up --build
```

### 4. Provide Your Prompt

The system will prompt you for a high-level development task. For example:

`"Create a simple Flask web application that displays 'Hello, World!' on the homepage."`

The AI crew will take it from there, and you can watch the magic happen in your terminal.

## 🔧 Technology Stack

- **Orchestration:** [CrewAI](https://www.crewai.com/)
- **Python:** 3.13
- **LLM Gateway:** [LiteLLM](https://litellm.ai/)
- **Web Demo:** Flask
- **E2E Testing:** Playwright
- **Security:** Bandit
- **Packaging:** UV

##🤝 Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue.

## 📜 License

This project is licensed under the MIT License. See the `LICENSE` file for details.