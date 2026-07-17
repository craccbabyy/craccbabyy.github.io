#!/usr/bin/env python3
from textnode import *

# STATIC SITE GEN SUPPORTS THE FOLLOWING 6 TYPES OF MD BLOCKS:
	# paragraph, heading, code, quote, unordered list, ordered list

def main():
	text = "this is a string of text"
	text_type = TextType.BOLD
	url = "homestarrunner.com"
	newTextNode = TextNode(text, text_type, url)
	print(f"new text node is: {newTextNode}")


main()

