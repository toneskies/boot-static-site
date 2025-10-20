import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
    def test_diff_text(self):
        node = TextNode("first text", TextType.BOLD)
        node2 = TextNode("second text", TextType.BOLD)
        self.assertNotEqual(node, node2)
    def test_diff_url(self):
        node = TextNode("first text", TextType.BOLD, "first url")
        node2 = TextNode("first text", TextType.BOLD, "second url")
        self.assertNotEqual(node, node2)
    

if __name__ == "__main__":
    unittest.main()