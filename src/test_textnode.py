#!/usr/bin/env python3

import unittest
from textnode import *

class TestTextNode(unittest.TestCase):
    
    ## text node to html node
	def test_text(self):
		node = TextNode("This is a text node", TextType.TEXT)
		node2 = TextNode("bad jokes are funny", TextType.ITALIC)
		html_node = text_node_to_html_node(node)
		self.assertEqual(html_node.tag, None)
		self.assertEqual(html_node.value, "This is a text node")

		imgNode = TextNode("bad jokes are funny", TextType.IMAGE)
		self.assertEqual(node2.text, imgNode.text)
    
    
    ## basic tests
	def test_eq(self):
		node = TextNode("This is a text node", TextType.BOLD)
		node2 = TextNode("This is a text node", TextType.BOLD)
		self.assertEqual(node, node2)

	def test_ineq(self):
		node = TextNode("Any comment will do", TextType.ITALIC)
		node2 = TextNode("Any comment will do", TextType.BOLD)
		self.assertNotEqual(node, node2)

	def test_empty_url(self):
		node = TextNode("Go Eagles", TextType.TEXT, url="")
		node2 = TextNode("Go Eagles", TextType.TEXT, url="")
		self.assertEqual(node, node2)

	def test_url_none(self):
		node = TextNode("Go Eagles", TextType.CODE, url=None)
		node2 = TextNode("Go Eagles", TextType.CODE, url="")
		self.assertNotEqual(node, node2)

if __name__ == "__main__":
	unittest.main()

