import unittest

from htmlnode import HTMLNode, LeafNode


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


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_notag(self):
        node = LeafNode(None, "Hello, world!")
        self.assertEqual(node.to_html(), "Hello, world!")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Hello, world!", {"href": "https://www.google.com", "foo": "bar"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com" foo="bar">Hello, world!</a>')
