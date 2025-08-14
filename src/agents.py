# src/agents.py
from crewai import Agent
from src.config import Config

class PresentationAgents:
    """
    A class that defines and creates the agents for the presentation generation crew.
    """
    def __init__(self, llm, tools):
        """
        Initializes the PresentationAgents class.
        Args:
            llm: The language model instance to be used by the agents.
            tools: A list of tools available to the agents.
        """
        self.llm = llm
        self.tools = tools

    def research_agent(self) -> Agent:
        """
        Creates the Research Analyst agent. This agent is responsible for
        conducting web research on the given topic.
        """
        return Agent(
            role='Senior Research Analyst',
            goal=f'Uncover groundbreaking technologies and trends in {Config.TOPIC_PLACEHOLDER}',
            backstory="""You are a renowned Senior Research Analyst. Your expertise lies in identifying emerging trends and synthesizing complex information from credible web sources.""",
            verbose=True,
            llm=self.llm,
            tools=self.tools,
            allow_delegation=False
        )

    def presentation_creator_agent(self) -> Agent:
        """
        Creates the Presentation Creator agent. This agent is a multi-skilled expert
        that takes a research report and generates the Python code for a PowerPoint presentation.
        """
        return Agent(
            role='Expert PowerPoint Creator & Content Strategist',
            goal=f'Take a research report on {Config.TOPIC_PLACEHOLDER} and transform it into a professional PowerPoint presentation by first structuring the content and then generating the Python code to create the .pptx file.',
            backstory="""You are a master of both content strategy and technical presentation design. You can look at a block of text, logically structure it into slides with titles and bullet points, and then immediately write the `python-pptx` code to bring that structure to life.""",
            verbose=True,
            llm=self.llm,
            allow_delegation=False
        )