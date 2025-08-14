# tests/test_config.py
import unittest
from unittest.mock import patch

from src.config import Config

class TestConfig(unittest.TestCase):

    @patch('src.config.os.getenv')
    def test_api_key_loading_success(self, mock_getenv):
        """Test that Config correctly loads keys by mocking os.getenv."""
        def get_env_side_effect(key):
            if key == "MISTRAL_API_KEY":
                return "test_mistral_key"
            return None
        
        mock_getenv.side_effect = get_env_side_effect
        
        test_config = Config()
        self.assertEqual(test_config.MISTRAL_API_KEY, "test_mistral_key")

    @patch('src.config.os.getenv')
    def test_api_key_loading_failure(self, mock_getenv):
        """Test that a ValueError is raised if os.getenv returns None for the key."""
        mock_getenv.return_value = None
        
        with self.assertRaisesRegex(ValueError, "MISTRAL_API_KEY is not set"):
            Config()

if __name__ == '__main__':
    unittest.main()