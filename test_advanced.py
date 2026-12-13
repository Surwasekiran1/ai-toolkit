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

    @patch("advanced.urllib.request.urlopen")
    def test_groq(self,open_url):
        open_url.return_value.__enter__.return_value.read.return_value='{"choices":[{"message":{"content":"ok"}}]}'
        self.assertEqual(chat("hi","model","groq","dummy"),"ok")
        request=open_url.call_args.args[0]
        self.assertEqual(request.get_header("Authorization"),"Bearer dummy")
    @patch("advanced.urllib.request.urlopen",side_effect=TimeoutError)
    def test_timeout(self,open_url):
        with self.assertRaises(TimeoutError): chat("hi","model")
