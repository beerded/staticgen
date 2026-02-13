import re
from htmlnode import HTMLNode, ParentNode, LeafNode
from markdown_blocks import (markdown_to_blocks,
                             block_to_block_type,
                             BlockType,
                            )
from inline_markdown import text_to_textnodes
from textnode import text_node_to_html_node


def markdown_to_html_node(markdown):
    """
    Takes a full markdown document and returns a single parent HTMLNode.

    That parent HTMLNode contains many child HTMLNodes
    """
    blocks = markdown_to_blocks(markdown)
    nodes = []
    for block in blocks:
        blocktype = block_to_block_type(block)
        node = markdown_block_to_html_node(block, blocktype)
        nodes.append(node)
    parent_node = ParentNode("div", children=nodes)
    return parent_node

def extract_title(markdown):
    """
    Extracts the h1 header from the markdown file and returns it

    Raises an exception if there is no h1 header
    """
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        if block_to_block_type(block) == BlockType.HEADING:
            html_node = heading_to_html_node(block)
            if html_node.tag == "h1":
                title = block[2:]
                return title.strip()
    raise ValueError(f"No title found in markdown document")


def markdown_block_to_html_node(block, blocktype):
    """
    Creates an HTMLNode with the data from block based on
    blocktype
    """
    if blocktype == BlockType.PARAGRAPH:
        return paragraph_to_html_node(block)
    if blocktype == BlockType.QUOTE:
        return quoteblock_to_html_node(block)
    if blocktype == BlockType.UNORDEREDLIST:
        return unordered_list_to_html_node(block)
    if blocktype == BlockType.ORDEREDLIST:
        return ordered_list_to_html_node(block)
    if blocktype == BlockType.HEADING:
        return heading_to_html_node(block)
    if blocktype == BlockType.CODE:
        return codeblock_to_html_node(block)

def text_to_children(text):
    """
    Takes a text string and returns a list of HTMLNodes
    that represent the inline markdown

    Should be similar to TextNode->HTMLNode
    """
    text_nodes = text_to_textnodes(text)
    html_nodes = []
    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        html_nodes.append(html_node)
    return html_nodes

def paragraph_to_html_node(block):
    text = block.replace("\n", " ")
    children = text_to_children(text)
    return ParentNode("p", children)

def quoteblock_to_html_node(block):
    text = re.sub(r"> ?","", block)
    children = text_to_children(text)
    return ParentNode("blockquote", children)

def unordered_list_to_html_node(block):
    text = [re.sub(r"^- ","", line) for line in block.split("\n")]
    text = "\n".join(text)
    return ParentNode("ul", _list_to_html_node(text))

def ordered_list_to_html_node(block):
    text = [re.sub(r"^\d+\. ","", line) for line in block.split("\n")]
    text = "\n".join(text)
    return ParentNode("ol", _list_to_html_node(text))

def heading_to_html_node(block):
    heading = r"# "
    for i in range(1, 7):
        if block.startswith(heading):
            children = text_to_children(re.sub(heading, "", block))
            return ParentNode(f"h{i}", children)
        heading = r"#"+heading
    raise Exception(f"unrecognized heading in block: {block}")

def codeblock_to_html_node(block):
    text = re.sub(r"```\n?", "", block)
    code = LeafNode("code", text)
    return ParentNode("pre", [code])

def _list_to_html_node(block):
    items = []
    for line in block.split("\n"):
        item_children = text_to_children(line)
        items.append(ParentNode("li", item_children))
    return items
