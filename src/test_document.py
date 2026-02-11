import unittest

from document import markdown_to_html_node

class TestMarkdownToHTMLNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>"
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>"
        )

    def test_blockquotes(self):
        md = """
This is a paragraph, but here is a quote:

> Yep, this is a
> quote block, alright.
> It even contains _italicized_ text
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is a paragraph, but here is a quote:</p><blockquote>Yep, this is a\nquote block, alright.\nIt even contains <i>italicized</i> text</blockquote></div>"
        )

    def test_unorderedlist(self):
        md = """
- This is an
- unordered, **bold**ed
- list
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>This is an</li><li>unordered, <b>bold</b>ed</li><li>list</li></ul></div>"
        )

    def test_unorderedlist_tricksy_hobbit(self):
        md = """
- This is an
- unordered, **bold**ed
- list
- with an extra "- " in it ;)
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>This is an</li><li>unordered, <b>bold</b>ed</li><li>list</li><li>with an extra \"- \" in it ;)</li></ul></div>"
        )

    def test_orderedlist(self):
        md = """
1. This is an
2. unordered, **bold**ed
3. list
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>This is an</li><li>unordered, <b>bold</b>ed</li><li>list</li></ol></div>"
        )

    def test_orderedlist_tricksy_hobbit(self):
        md = """
1. This is an
2. unordered, **bold**ed 2. -- see what I did there?
3. list
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>This is an</li><li>unordered, <b>bold</b>ed 2. -- see what I did there?</li><li>list</li></ol></div>"
        )

    def text_header_with_no_inline_markup(self):
        md = """
# This is an h1 header
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>This is an h1 header</h1></div>"
        )

    def text_header_with_inline_markup(self):
        md = """
### This is an h3 header with _italic_ elements
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h3>This is an h3 header with <i>italic</i> elements</h3></div>"
        )

    def text_h6_header(self):
        md = """
###### This is an h6 header
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h6>This is an h6 header</h6></div>"
        )

    def text_h7_paragraph(self):
        md = """
####### This is just a paragraph
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is just a paragraph</p></div>"
        )

    def text_h3_tricksy_hobbit(self):
        md = """
### ### This is an h3 header
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h3>### This is an h3 header</h3></div>"
        )
