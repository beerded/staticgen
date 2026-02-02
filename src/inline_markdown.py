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
    image_regexp=r"!\[(.*?)\]\((https?:\/\/[a-z,A-Z,0-9,/,\.]+)\)"
    matches = re.findall(image_regexp, text)
    return matches

def extract_markdown_links(text):
    image_regexp=r"(?<!!)\[(.*?)\]\((https?:\/\/[a-z,A-Z,0-9,/,\.]+)\)"
    matches = re.findall(image_regexp, text)
    return matches
