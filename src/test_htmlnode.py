import unittest

from htmlnode import HTMLNode


class TestTextNode(unittest.TestCase):
    def test_props_none(self):
        html_node = HTMLNode(None, None, None, None)
        self.assertEqual(html_node.props, None)
    def test_props_empty(self):
        html_node = HTMLNode(None, None, None, {})
        self.assertEqual(html_node.props, {})
    def test_props_href(self):
        html_node = HTMLNode(None, None, None, {"href": "https://www.google.com", "target": "_blank"})
        html_prop = html_node.props_to_html()
        self.assertEqual(html_prop, ' href="https://www.google.com" target="_blank"')

if __name__ == "__main__":
    unittest.main()