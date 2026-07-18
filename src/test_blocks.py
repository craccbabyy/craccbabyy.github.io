from blocks import *

import unittest

class Test_convert_to_HTML(unittest.TestCase):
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
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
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
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

## here just testing the BlockType enums being returned by block_to_block_type() 

class Test_blocks(unittest.TestCase):
    
    def test_ordy_list(self):
        block = """
1. this is a list
2. it is considered to be
3. more specifically
4. an "ordered list"
5. hence the numbers
"""
        self.assertEqual(block_to_block_type(block), BlockType.OL)
        
    def test_unordy_list(self):
        block = """
- this is a list
- it is considered to be
- more specifically
- an "UN ordered list"
- hence the lack of numbers
"""
        self.assertEqual(block_to_block_type(block), BlockType.UL)
        
    def test_quote(self):
        block = """
> this is a quote
> it is considered to be
> valid as each line
> begins with the gt or
> greater-than symbol
"""
        self.assertEqual(block_to_block_type(block), BlockType.Q)
    
    def test_block_to_block_type_code(self):
        block = "```\nprint('hello world')\n```"
        self.assertEqual(block_to_block_type(block), BlockType.C)

    def test_block_to_block_type_not_code(self):
        block = "```\nprint('hello world')"
        self.assertEqual(block_to_block_type(block), BlockType.P)





if __name__ == "__main__":
    unittest.main()
