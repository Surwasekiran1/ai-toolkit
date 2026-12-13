import unittest
from toolkit import estimate,render
class TestPrompts(unittest.TestCase):
    def test_estimate(self):
        self.assertEqual(estimate("hello"),2)
        self.assertEqual(estimate(""),0)
    def test_render(self):
        self.assertEqual(render("Hello {name}",{"name":"World"}),"Hello World")
