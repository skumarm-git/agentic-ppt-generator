# src/tasks.py
from crewai import Task
from src.config import Config

class PresentationTasks:
    """
    A class that defines and creates the tasks for the presentation generation crew.
    """
    def research_task(self, agent: 'Agent') -> Task:
        """
        Creates the research task. This task instructs the research agent to
        conduct a comprehensive analysis of the topic.
        """
        return Task(
            description=f"Conduct a comprehensive analysis of the latest trends, challenges, and opportunities in {Config.TOPIC_PLACEHOLDER}. Your final answer MUST be a detailed report summarizing your findings.",
            expected_output=f'A comprehensive report of 3-4 paragraphs, detailing the key findings on {Config.TOPIC_PLACEHOLDER}.',
            agent=agent
        )

    def presentation_creation_task(self, agent: 'Agent', context_task: Task) -> Task:
        """
        Creates the presentation creation task. This is a multi-step task that instructs
        the creator agent to structure content and then generate Python code for the PPTX file.
        """
        return Task(
            description="""Based on the provided research report, create a complete PowerPoint presentation.
            First, you must structure the content into a logical flow with a title slide, introduction, 3-4 key topic slides, and a conclusion.
            Second, you must generate the complete Python code to create this presentation using the `python-pptx` library.
            
            IMPORTANT: 
            - Your final output MUST BE ONLY the raw Python code required to create the presentation.
            - The code must be a complete, self-contained script and directly executable by Python's `exec()` function.
            - The generated code MUST NOT attempt to add any images from local file paths.
            - Do not include the markdown ```python tag or any explanation.""",
            expected_output='A raw string containing the full, executable Python script to generate the .pptx file based on the research provided.',
            agent=agent,
            context=[context_task]  # This task depends on the research task's output
        )