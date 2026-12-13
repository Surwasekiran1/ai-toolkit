import unittest
from unittest.mock import patch,MagicMock
from advanced import chat
class AdvancedTests(unittest.TestCase):
    @patch("advanced.urllib.request.urlopen")
    def test_ollama(self,open_url):
        open_url.return_value.__enter__.return_value.read.return_value='{"message":{"content":"hello"}}'
        self.assertEqual(chat("hi","model"),"hello")
    def test_provider(self):
        with self.assertRaises(ValueError): chat("hi","model","unknown")
