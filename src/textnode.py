#!/usr/bin/env python3
from enum import Enum
from typing import Optional
from htmlnode import LeafNode
class TextType(Enum):
	TEXT = "plain"		# regular text 
	BOLD = "bold"			# **Bold text**
	ITALIC = "italic"		# _Italic text_
	CODE = "code"			# `Code text`
	LINK = "links"			# [anchor text](url)	- link format
	IMAGE = "images"		# ![alt text](url) 		- images format

class TextNode:
    def __init__(self, text: str, text_type: TextType, url: Optional[str] = None) -> None:
        self.text: str = text
        self.text_type: TextType = text_type
        self.url: Optional[str] = url
        
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TextNode):
            return False
        return (self.text == other.text) and (self.text_type == other.text_type) and (self.url == other.url)
        
    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
    
def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    match text_node.text_type:
        case TextType.TEXT:
            newLeafNode = LeafNode(tag=None, value=text_node.text)
            return newLeafNode
        case TextType.BOLD:
            newLeafNode = LeafNode(tag="b", value=text_node.text)
            return newLeafNode
        case TextType.ITALIC:
            newLeafNode = LeafNode(tag="i", value=text_node.text)
            return newLeafNode
        case TextType.CODE:
            newLeafNode = LeafNode(tag="code", value=text_node.text)
            return newLeafNode
        case TextType.LINK:
            newLeafNode = LeafNode(tag="a", value=text_node.text, props={"href": text_node.url})
            return newLeafNode
        case TextType.IMAGE:
            prop_dict = {"src": text_node.url, "alt": text_node.text}
            newLeafNode = LeafNode(tag="img", value="", props=prop_dict)
            return newLeafNode
        case _:
            raise Exception("invalid text type")


