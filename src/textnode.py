#!/usr/bin/env python3
from enum import Enum
from typing import Optional

class TextType(Enum):
	PLAIN = "plain"		# regular text 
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
    
    


