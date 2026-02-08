from enum import Enum
import re

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDEREDLIST = "unordered_list"
    ORDEREDLIST = "ordered_list"

def markdown_to_blocks(markdown):
    blocks = list(filter(lambda x: x != "", map(lambda x: x.strip(), markdown.split("\n\n"))))
    return blocks

def block_to_block_type(block):
    if re.match(r"\#{1,6} ", block):
        return BlockType.HEADING
    if re.match(r"`{3}\n[\s\S]*?`{3}$", block):
        return BlockType.CODE
    lines = block.split("\n")
    if all([line.startswith(">") for line in lines]):
        return BlockType.QUOTE
    if all([line.startswith("- ") for line in lines]):
        return BlockType.UNORDEREDLIST
    isORDEREDLIST = True
    for i in range(1, len(lines)+1):
        isORDEREDLIST = lines[i-1].startswith(f"{i}. ") and isORDEREDLIST
    if isORDEREDLIST:
        return BlockType.ORDEREDLIST
    else:
        return BlockType.PARAGRAPH

