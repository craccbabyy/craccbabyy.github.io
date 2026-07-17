#!/usr/bin/env python3
from enum import Enum
import re

class BlockType(Enum):
    P = "paragraph"
    H = "heading"
    C = "code"
    Q = "quote"
    UL = "unordered_list"
    OL = "ordered_list"
    
def block_to_block_type(block) -> BlockType: # read block and return it's TYPE
    block = block.strip() # clean it just in case
    if block.startswith("#"): # type is heading
        parts = block.split(" ", maxsplit=1) # separate text from ###'s
        if 1 <= len(parts[0]) <= 6 and all(char == "#" for char in parts[0]):
            return BlockType.H
    
    if block.startswith("```\n") and block.endswith("```"): # type is code
        inner = block[4:-3]
        if inner.strip() != "":                 # make sure not empty
            return BlockType.C
    
    ## need to evaluate each line for quote/list
    lines = block.splitlines()
    
    # quote
    if all(line.startswith(">") for line in lines):     # type is quote - each line must begin with gt ">"
        return BlockType.Q
    
    # unordered list
    if all(line.startswith("-") for line in lines):     # type is Unordered List - each line must begin with "-"
        if all(len(line) >= 2 for line in lines):       # make sure not empty lines
            return BlockType.UL
    
    # ordered list
    if lines[0].strip().startswith("1."):     # each line must increment starting sequentially at '1. ', '2. ', '3. ' 
        is_ol = True
        for i, line in enumerate(lines):
            prefix = f"{i+1}."
            if not line.strip().startswith(prefix):
                is_ol = False
                break
        if is_ol:
            return BlockType.OL
        
    ## OTHERWISE : it qualifies as a PARAGRAPH
    return BlockType.P 