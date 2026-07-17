import unittest
from delimiter import *
'''
For invalid Markdown cases, use assertRaises instead:

    with self.assertRaises(Exception):
        split_nodes_delimiter([node], "`", TextType.CODE)
'''
# still missing links split 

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

class TestDelimiter(unittest.TestCase):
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
