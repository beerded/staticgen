from enum import Enum
from htmlnode import LeafNode

class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"


class TextNode:
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        return (self.text == other.text and
                self.text_type == other.text_type and
                self.url == other.url)

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"


def text_node_to_html_node(text_node):
    if text_node.text_type == TextType.TEXT:
        return LeafNode(None, text_node.text)
    if text_node.text_type == TextType.BOLD:
        return LeafNode("b", text_node.text)
    if text_node.text_type == TextType.ITALIC:
        return LeafNode("i", text_node.text)
    if text_node.text_type == TextType.CODE:
        return LeafNode("code", text_node.text)
    if text_node.text_type == TextType.LINK:
        return LeafNode("a", text_node.text, props={"href": text_node.url})
    if text_node.text_type == TextType.IMAGE:
        return LeafNode("img", "", props={"src": text_node.url, "alt": text_node.text})
    raise Exception(f"Unrecognized text type: {text_node.text_type}")

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    if delimiter not in ["**", "_", "`"]:
        raise Exception(f"Invalid Markdown, {delimiter} is not a valid markdown delimiter")

    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type is not TextType.TEXT:
            new_nodes.append(old_node)
            continue
        delimiter_count = old_node.text.count(delimiter)
        if delimiter_count % 2 != 0:
            raise Exception(f"Invalid Markdown, missing closing \"{delimiter}\" delimiter")
        tokenized_text_array = old_node.text.split(delimiter)
        for i in range(len(tokenized_text_array)):
            if i % 2 == 0:
                if tokenized_text_array[i]:
                    new_nodes.append(TextNode(tokenized_text_array[i], TextType.TEXT))
            else:
                if delimiter == "**":
                    new_nodes.append(TextNode(tokenized_text_array[i], TextType.BOLD))
                if delimiter == "_":
                    new_nodes.append(TextNode(tokenized_text_array[i], TextType.ITALIC))
                if delimiter == "`":
                    new_nodes.append(TextNode(tokenized_text_array[i], TextType.CODE))
    return new_nodes

