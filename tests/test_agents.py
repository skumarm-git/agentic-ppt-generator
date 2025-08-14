# tests/test_agents.py
import unittest
from unittest.mock import patch, MagicMock
from src.agents import PresentationAgents

# **THE DEFINITIVE FIX:** Import a REAL, simple tool class from the library.
# FileReadTool is a perfect candidate as it's simple to instantiate.
from crewai_tools import FileReadTool
from crewai.llm import LLM

class TestPresentationAgents(unittest.TestCase):

    def setUp(self):
        """Set up a mock LLM and a valid mock tool for testing."""
        self.mock_llm = MagicMock()
        
        # 1. Create a REAL instance of a tool from the library.
        # This instance will pass the Agent's Pydantic validation.
        self.mock_file_read_tool = FileReadTool()
        
        # 2. Use patch.object to find this specific instance and mock its '_run' method.
        # This ensures that even though the tool is real, it won't actually
        # touch the filesystem during our test. It makes this a true unit test.
        self.run_patcher = patch.object(
            self.mock_file_read_tool, 
            '_run', 
            return_value="mocked file content"
        )
        self.mock_run = self.run_patcher.start() # Start the patch
        
        # Now, create the agents class with the valid, patched tool.
        self.agents = PresentationAgents(self.mock_llm, [self.mock_file_read_tool])

    def tearDown(self):
        """Stop the patcher to ensure mocks don't leak between tests."""
        self.run_patcher.stop()

    def test_research_agent_creation(self):
        """Test if the research agent is created with the correct parameters."""
        agent = self.agents.research_agent()
        self.assertEqual(agent.role, 'Senior Research Analyst')
        self.assertIn('{topic}', agent.goal)
        self.assertFalse(agent.allow_delegation)
        
        # Check that our mock tool was correctly assigned and is the right type.
        self.assertEqual(len(agent.tools), 1)
        self.assertIsInstance(agent.tools[0], FileReadTool)

    def test_presentation_creator_agent_creation(self):
        """Test if the presentation creator agent is created correctly."""
        agent = self.agents.presentation_creator_agent()
        self.assertEqual(agent.role, 'Expert PowerPoint Creator & Content Strategist')
        self.assertFalse(agent.allow_delegation)

        # Check that the agent's llm attribute is an instance of the CrewAI wrapper.
        self.assertIsInstance(agent.llm, LLM)

if __name__ == '__main__':
    unittest.main()