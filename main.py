import logging
import typer
from typing_extensions import Annotated

from src.config import Config
from src.agents import PresentationAgents
from src.tasks import PresentationTasks
from src.presentation_generator import generate_from_code

from crewai import Crew, Process
from crewai_tools import SerperDevTool
from langchain_mistralai import ChatMistralAI
from litellm.exceptions import RateLimitError, AuthenticationError

# Setup basic logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class CrewRunner:
    """
    A class to encapsulate the setup, assembly, and execution of the CrewAI crew.
    This promotes modularity and makes the main script cleaner.
    """
    def __init__(self, topic: str):
        """
        Initializes the CrewRunner with a specific topic and sets up the environment.
        """
        self.topic = topic
        self.config = Config()
        self._setup_llm_and_tools()

    def _setup_llm_and_tools(self):
        """
        Private method to initialize the LLM and any necessary tools.
        """
        self.llm = ChatMistralAI(
            model=self.config.MODEL_NAME,
            api_key=self.config.MISTRAL_API_KEY,
            endpoint=self.config.API_ENDPOINT
        )
        self.search_tool = SerperDevTool() if self.config.SERPER_API_KEY else None
        if not self.search_tool:
            logging.warning("SERPER_API_KEY not found. Live research will be disabled.")

    def run(self):
        """
        Assembles and runs the CrewAI crew, then handles the results.
        This method contains the core operational logic and exception handling.
        """
        try:
            # 1. Assemble the crew
            agents_factory = PresentationAgents(self.llm, [self.search_tool] if self.search_tool else [])
            tasks_factory = PresentationTasks()

            researcher = agents_factory.research_agent()
            creator = agents_factory.presentation_creator_agent()

            research_task = tasks_factory.research_task(researcher)
            presentation_task = tasks_factory.presentation_creation_task(creator, research_task)

            crew = Crew(
                agents=[researcher, creator],
                tasks=[research_task, presentation_task],
                process=Process.sequential,
                verbose=True
            )

            # 2. Kick off the crew's work
            logging.info(f"🚀 Starting crew for topic: {self.topic}")
            result = crew.kickoff(inputs={'topic': self.topic})
            
            # 3. Process the result
            logging.info("\n\n🎉 Crew finished! Generating presentation file...")
            generate_from_code(str(result), self.topic)

        except AuthenticationError:
            logging.error("❌ Authentication Failed. Please check if your MISTRAL_API_KEY is correct in the .env file.")
            raise typer.Exit(code=1)
        except RateLimitError as e:
            logging.error(f"❌ Mistral API Rate Limit Exceeded. The service is busy. Please try again later. Details: {e}")
            raise typer.Exit(code=1)   
        except Exception as e:
            logging.error(f"An unexpected error occurred during the crew run: {e}")
            raise typer.Exit(code=1)

# --- Command-Line Interface Definition ---
app = typer.Typer(
    help="An AI-powered application to research a topic and generate a PowerPoint presentation."
)

@app.callback(invoke_without_command=True)
def main(
    topic: Annotated[
        str,
        typer.Argument(help="The topic for the presentation. If not provided, you will be prompted.")
    ] = None,
):
    """
    The main CLI entry point. It instantiates and runs the CrewRunner.
    """
    if not topic:
        topic = typer.prompt("Please enter the topic for the presentation")
        if not topic:
            print("No topic entered. Exiting.")
            raise typer.Exit()
            
    runner = CrewRunner(topic=topic)
    runner.run()

if __name__ == "__main__":
    app()