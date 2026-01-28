import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html1(self):
        props = {
            "href": "https://www.google.com",
            "img": "foo.jpg"
        }
        node = HTMLNode(props=props)
        expected = ' href="https://www.google.com" img="foo.jpg"'
        self.assertEquals(node.props_to_html(), expected)

    def test_props_to_html_empty_props(self):
        props = {}
        node = HTMLNode(props=props)
        expected = ''
        self.assertEquals(node.props_to_html(), expected)

    def test_props_to_html_no_props(self):
        node = HTMLNode()
        expected = ''
        self.assertEquals(node.props_to_html(), expected)

