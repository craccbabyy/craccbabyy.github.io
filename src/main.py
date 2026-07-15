#!/usr/bin/env python3
from textnode import *

def main():
	text = "this is a string of text"
	text_type = TextType.BOLD_TEXT
	url = "homestarrunner.com"
	newTextNode = TextNode(text, text_type, url)
	print(f"new text node is: {newTextNode}")


main()

