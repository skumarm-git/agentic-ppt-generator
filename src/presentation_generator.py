# src/presentation_generator.py
import logging
from pptx import Presentation
from pptx.util import Inches

def generate_from_code(code_string: str, topic: str) -> str:
    """
    Executes the AI-generated Python code to create a PowerPoint file.

    Args:
        code_string: A string containing the Python code to be executed.
        topic: The topic of the presentation, used for the filename.

    Returns:
        The filename of the generated presentation.
    """
    try:
        filename = f"{topic.replace(' ', '_').lower()}_presentation.pptx"
        logging.info(f"Executing generated code to create PowerPoint file: {filename}")

        # The globals dict provides the necessary libraries to the exec scope
        exec_globals = {
            "Presentation": Presentation,
            "Inches": Inches,
            "filename": filename
        }
        
        exec(code_string, exec_globals)
        
        logging.info(f"Successfully created presentation: {filename}")
        return filename
    except SyntaxError as e:
        logging.error(f"AI generated invalid Python code. Cannot execute. Details: {e}")
        raise
    except FileNotFoundError as e:
        logging.error(f"Error: The AI-generated code tried to access a file that does not exist: {e}")
        raise
    except Exception as e:
        logging.error(f"An unexpected error occurred while executing the generated Python code: {e}")
        raise