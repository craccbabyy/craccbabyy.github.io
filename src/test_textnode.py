#!/usr/bin/env python3

import unittest
from textnode import TextNode, TextType

class TestTextNode(unittest.TestCase):
	def test_eq(self):
		node = TextNode("This is a text node", TextType.BOLD)
		node2 = TextNode("This is a text node", TextType.BOLD)
		self.assertEqual(node, node2)

	def test_ineq(self):
		node = TextNode("Any comment will do", TextType.ITALIC)
		node2 = TextNode("Any comment will do", TextType.BOLD)
		self.assertNotEqual(node, node2)

	def test_empty_url(self):
		node = TextNode("Go Eagles", TextType.PLAIN, url="")
		node2 = TextNode("Go Eagles", TextType.PLAIN, url="")
		self.assertEqual(node, node2)

	def test_url_none(self):
		node = TextNode("Go Eagles", TextType.CODE, url=None)
		node2 = TextNode("Go Eagles", TextType.CODE, url="")
		self.assertNotEqual(node, node2)

	if __name__ == "__main__":
		unittest.main()

