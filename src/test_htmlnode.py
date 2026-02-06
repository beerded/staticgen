import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html1(self):
        props = {
            "href": "https://www.google.com",
            "img": "foo.jpg"
        }
        node = HTMLNode(props=props)
        expected = ' href="https://www.google.com" img="foo.jpg"'
        self.assertEqual(node.props_to_html(), expected)

    def test_props_to_html_empty_props(self):
        props = {}
        node = HTMLNode(props=props)
        expected = ''
        self.assertEqual(node.props_to_html(), expected)

    def test_props_to_html_no_props(self):
        node = HTMLNode()
        expected = ''
        self.assertEqual(node.props_to_html(), expected)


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

class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_no_children(self):
        parent_node = ParentNode("div", [])
        with self.assertRaises(ValueError) as context:
            parent_node.to_html()

        self.assertTrue('Parent Node must have children' in str(context.exception))

    def test_to_html_with_multiple_children(self):
        child_node = LeafNode("span", "child")
        child_node2 = LeafNode("p", "WooHoo!")
        parent_node = ParentNode("div", [child_node,child_node2])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span><p>WooHoo!</p></div>")

    def test_to_html_with_no_tag(self):
        child_node = ParentNode("span", "child")
        parent_node = ParentNode(None, [child_node])
        with self.assertRaises(ValueError) as context:
            parent_node.to_html()

        self.assertTrue('Parent Node must have tag' in str(context.exception))

if __name__ == "__main__":
    unittest.main()
