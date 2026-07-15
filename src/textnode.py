#!/usr/bin/env python3
from enum import Enum
from typing import Optional

class TextType(Enum):
	PLAIN_TEXT = "plain"		# regular text 
	BOLD_TEXT = "bold"			# **Bold text**
	ITALIC_TEXT = "italic"		# _Italic text_
	CODE_TEXT = "code"			# `Code text`
	LINK_TEXT = "links"			# [anchor text](url)	- link format
	IMAGES_TEXT = "images"		# ![alt text](url) 		- images format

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
    
    


