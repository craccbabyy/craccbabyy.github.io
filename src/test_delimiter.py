import unittest
from delimiter import *
from blocks import markdown_to_blocks
'''
For invalid Markdown cases, use assertRaises instead:

    with self.assertRaises(Exception):
        split_nodes_delimiter([node], "`", TextType.CODE)
'''

class Test_md_to_block(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
class Test_Splitter(unittest.TestCase):
    
    ## tester of the tests:
    def test_sanity(self):              ### sanity checker
        self.assertNotEqual(1, 2)           ### SIMPLY TOGGLE THE "assertNotEqual" TO "assertEqual" to invoke an error
    
    # still missing links split test (only tested images split after that step)
    
    def test_partial_split(self):
        text = "This is **text** with a bold"
        nodes_list = [TextNode(text, TextType.TEXT)]
        #print(nodes_list)
        
        nodes_list2 = split_nodes_delimiter(nodes_list, "**", TextType.BOLD)
        #print(nodes_list2)

        checker1 = TextNode("This is ", TextType.TEXT)
        checker2 = TextNode("text", TextType.BOLD)
        checker3 = TextNode(" with a bold", TextType.TEXT)
        node_checker_list = [checker1, checker2, checker3]
        
        self.assertEqual(nodes_list2, node_checker_list)

    ## test the new "full splitter" - text_to_textnodes ->
    def test_split_multiple(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        correct_output = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        test_output = text_to_textnodes(text)
        # self.assertNotEqual(test_output, correct_output)
        self.assertEqual(test_output, correct_output)

    # func split md
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )


# function : split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]

class Test_Delimiter(unittest.TestCase):
    def test_error_one(self):
        nodeBroken = TextNode("bad jokes `are `not` funny", TextType.TEXT)
        input_list = [nodeBroken]
        with self.assertRaises(Exception):
            split_nodes_delimiter(input_list, "`", TextType.CODE)
        
    def test_basic(self):
        nodeNil = TextNode("bad jokes are funny", TextType.TEXT)
        nodeOne = TextNode("bad jokes are **very** funny", TextType.BOLD)
        
    def test_code(self):
        nodeTwo = TextNode("hello `code` world", TextType.TEXT)
        input_list = [nodeTwo]
        
        miniNodeOne = TextNode("hello ", TextType.TEXT)
        miniNodeTwo = TextNode("code", TextType.CODE)
        miniNodeThree = TextNode(" world", TextType.TEXT)
        test_list = [miniNodeOne, miniNodeTwo, miniNodeThree]
        
        nodeTwoSplitted = split_nodes_delimiter(input_list, delimiter="`", text_type=TextType.CODE)
    
        self.assertEqual(nodeTwoSplitted, test_list)
        
    def test_bold(self):
        boldNode = TextNode("Hello **bold** world", TextType.TEXT)
        input_list = [boldNode]
        
        blobOne = TextNode("Hello ", TextType.TEXT)
        blobTwo = TextNode("bold", TextType.BOLD)
        blobThree = TextNode(" world", TextType.TEXT)
        test_list = [blobOne, blobTwo, blobThree]
        
        nodeSplit = split_nodes_delimiter(input_list, delimiter="**", text_type=TextType.BOLD)
        
        self.assertEqual(nodeSplit, test_list)

    def test_italic(self):
        italicNode = TextNode("Hello _italic_ world", TextType.TEXT)
        blobOne = TextNode("Hello ", TextType.TEXT)
        blobTwo = TextNode("italic", TextType.ITALIC)
        blobThree = TextNode(" world", TextType.TEXT)
        test_list = [blobOne, blobTwo, blobThree]
        nodeSplit = split_nodes_delimiter([italicNode], delimiter="_", text_type=TextType.ITALIC)
        self.assertEqual(test_list, nodeSplit)

        '''
        split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]
        ** for TextType.BOLD
        _ for TextType.ITALIC
        '''
if __name__ == "__main__":
    unittest.main()