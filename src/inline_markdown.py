import re
from textnode import TextNode, TextType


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
                new_nodes.append(TextNode(tokenized_text_array[i], text_type))
    return new_nodes

def extract_markdown_images(text):
    image_regexp=r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(image_regexp, text)
    return matches

def extract_markdown_links(text):
    image_regexp=r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(image_regexp, text)
    return matches

def split_nodes_image(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type is not TextType.TEXT:
            new_nodes.append(old_node)
            continue
        matches = extract_markdown_images(old_node.text)
        if not matches:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        for match in matches:
            (image_alt, image_link) = match
            sections = original_text.split(f"![{image_alt}]({image_link})", 1)
            before_image = sections[0]
            if before_image:
                new_nodes.append(TextNode(before_image, TextType.TEXT))
            new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_link))
            if len(sections) > 1:
                original_text = sections[1]
                if match is matches[-1] and original_text:
                    new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes):
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type is not TextType.TEXT:
            new_nodes.append(old_node)
            continue
        matches = extract_markdown_links(old_node.text)
        if not matches:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        for match in matches:
            (link_text, link_addr) = match
            sections = original_text.split(f"[{link_text}]({link_addr})", 1)
            before_image = sections[0]
            if before_image:
                new_nodes.append(TextNode(before_image, TextType.TEXT))
            new_nodes.append(TextNode(link_text, TextType.LINK, link_addr))
            if len(sections) > 1:
                original_text = sections[1]
                if match is matches[-1] and original_text:
                    new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes

def text_to_textnodes(text):
    node = TextNode(text, TextType.TEXT)
    new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
    new_nodes = split_nodes_delimiter(new_nodes, "_", TextType.ITALIC)
    new_nodes = split_nodes_delimiter(new_nodes, "`", TextType.CODE)
    new_nodes = split_nodes_image(new_nodes)
    new_nodes = split_nodes_link(new_nodes)
    return new_nodes
