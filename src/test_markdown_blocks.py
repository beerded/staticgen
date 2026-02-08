import unittest

from markdown_blocks import (markdown_to_blocks,
                             block_to_block_type,
                             BlockType,)


class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is a **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is a **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_many_empty_lines(self):
        md = """
This is a **bolded** paragraph


This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line




- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is a **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )


class TestBlockToBlockType(unittest.TestCase):
    def test_block_to_block_type_heading(self):
        block = "## This is a heading"
        blocktype = block_to_block_type(block.lstrip())
        self.assertEqual(blocktype, BlockType.HEADING)

    def test_block_to_block_type_heading_too_many_hashes(self):
        block = "######### This is a heading"
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.PARAGRAPH)

    def test_block_to_block_type_codeblock(self):
        block = """
```
ls -la
```
"""
        block = block.lstrip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.CODE)

    def test_block_to_block_type_codeblock_too_many_backticks(self):
        block = """
````
ls -la
````
"""
        block = block.lstrip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.PARAGRAPH)

    def test_block_to_block_type_codeblock_unclosed_backticks(self):
        block = """
```
ls -la
"""
        block = block.lstrip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.PARAGRAPH)

    def test_block_to_block_type_codeblock_not_enough_backticks(self):
        block = """
``
ls -la
```
"""
        block = block.lstrip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.PARAGRAPH)

    def test_block_to_block_type_quoteblock(self):
        block = """
> this
> is
> a 
> quote block
"""
        block = block.strip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.QUOTE)

    def test_block_to_block_type_quoteblock_nospace(self):
        block = """
> this
> is
>a
> quote block
"""
        block = block.strip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.QUOTE)

    def test_block_to_block_type_quoteblock_correct_but_weird(self):
        block = """
> this
>>is
> a
>>>quote block
"""
        block = block.strip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.QUOTE)

    def test_block_to_block_type_quoteblock_last_line_wrong(self):
        block = """
> this
> is
> not
a quote block
"""
        block = block.strip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.PARAGRAPH)

    def test_block_to_unordered_list(self):
        block = """
- this
- is
- an
- unordered list block
"""
        block = block.strip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.UNORDEREDLIST)

    def test_block_to_unordered_list_nospace(self):
        block = """
-this
-is
-not an
-unordered list block
"""
        block = block.strip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.PARAGRAPH)

    def test_block_to_unordered_list_nodash(self):
        block = """
- this
- is
- not an
* unordered list block
"""
        block = block.strip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.PARAGRAPH)

    def test_block_to_ordered_list(self):
        block = """
1. this
2. is
3. an
4. ordered list block
"""
        block = block.strip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.ORDEREDLIST)

    def test_block_to_ordered_list_duplicate_number(self):
        block = """
2. this
2. is
3. not an
4. ordered list block
"""
        block = block.strip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.PARAGRAPH)

    def test_block_to_ordered_list_skipped_number(self):
        block = """
1. this
2. is
4. not an
5. ordered list block
"""
        block = block.strip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.PARAGRAPH)

    def test_block_to_ordered_list_missing_space(self):
        block = """
1. this
2.is
3. not an
4. ordered list block
"""
        block = block.strip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.PARAGRAPH)

    def test_block_to_ordered_list_added_leading_space(self):
        block = """
1. this
2. is
 3. not an
4. ordered list block
"""
        block = block.strip()
        blocktype = block_to_block_type(block)
        self.assertEqual(blocktype, BlockType.PARAGRAPH)

if __name__ == "__main__":
    unittest.main()
