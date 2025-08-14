# 🤖 Agentic Presentation Generator

An automated platform that performs research on a given topic and automatically generates a PowerPoint presentation using a CrewAI-powered agentic workflow and the Mistral API.

This project demonstrates a robust, modular architecture for building agentic applications, including configuration management, clear separation of concerns, and a professional command-line interface.

![Demo](httpsd://i.imgur.com/your-demo-image.gif)  <!-- Optional: Create a short GIF of the app running! -->

---

## ✨ Features

- **Automated Research:** An agent can autonomously search the web for up-to-date information on any topic (if enabled).
- **Content Synthesis:** An agent processes the research and structures a coherent narrative suitable for a presentation.
- **Automated Code Generation:** An agent writes and executes Python code using the `python-pptx` library to generate a `.pptx` file.
- **Modular & Extensible:** The code is refactored into clean modules for agents, tasks, and configuration, making it easy to extend or modify.
- **Professional CLI:** A simple and clear command-line interface powered by Typer.

## ⚙️ Installation & Setup

Follow these steps to set up and run the project locally.

### 1. Clone the Repository
Clone the project to your local machine:
```bash
git clone https://github.com/skumarm-git/agentic-ppt-generator.git
cd agentic-ppt-generator
```

### 2. Create a Virtual Environment
It's highly recommended to use a virtual environment to manage dependencies.
```bash
# Create the virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
Install all the required Python libraries from the `requirements.txt` file.
```bash
pip install -r requirements.txt
```

### 4. Configure API Keys
The application requires API keys to function.

-   Rename the `.env.example` file to `.env`.
-   Open the newly created `.env` file with a text editor.
-   Add your API keys:
    ```env
    # Get your Mistral API key from https://console.mistral.ai/
    MISTRAL_API_KEY="YOUR_MISTRAL_KEY_HERE"

    # (Optional) Get your Serper API key from https://serper.dev/ for live web research
    SERPER_API_KEY="YOUR_SERPER_KEY_HERE"
    ```
-   The application will work without a `SERPER_API_KEY`, but the research will be based only on the LLM's internal knowledge.

## 🚀 Usage

Run the application from your terminal by providing a topic. The command must be run from the root directory of the project.

```bash
python main.py "The Impact of Quantum Computing on Cybersecurity"
```

The script will start the agentic crew. You will see the agents' progress in the terminal. Once completed, a new PowerPoint file (e.g., `the_impact_of_quantum_computing_on_cybersecurity_presentation.pptx`) will be created in the project's root directory.

### CLI Help
For more information on the command, you can use the `--help` flag:
```bash
python main.py --help
```

---

## 🏗️ Project Structure

The project follows a standard Python application layout for clarity and maintainability:

```
presentation-agent-crew/
│
├── src/                      # Source code for the application
│   ├── __init__.py
│   ├── agents.py             # Defines the CrewAI agents
│   ├── tasks.py              # Defines the CrewAI tasks
│   ├── config.py             # Handles configuration loading
│   └── presentation_generator.py # Executes the AI-generated code
│
├── tests/                    # Unit and integration tests
│   ├── test_agents.py
│   └── test_config.py
│
├── main.py                   # Main entry point for the CLI
├── requirements.txt          # Project dependencies
├── README.md                 # This file
└── .env.example              # Template for environment variables
```

## 🧪 Running Tests

To ensure the integrity of the code, you can run the suite of unit tests.

```bash
python -m unittest discover tests
```
