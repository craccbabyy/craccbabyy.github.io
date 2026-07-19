#!/usr/bin/env python3
import os
from pathlib import Path
from enum import Enum
from htmlnode import *
from delimiter import *
from textnode import *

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

# takes a full document as input and returns a list of "block" strings
def markdown_to_blocks(document: str) -> list[str]:
    blocks = []
    raw_chunks = document.split("\n\n") # split document on double newline (blank line)
    
    for chunk in raw_chunks:
        block = chunk.strip()
        if block:
            blocks.append(block)
    # Split, clean, and filter in a single line
    # blocks = [block.strip() for block in document.split("\n\n") if block.strip()]
    
    return blocks

def markdown_to_html_node(markdown) -> HTMLNode: #output node will contain Child HTMLNodes- which represent the nested elements
    blocks = markdown_to_blocks(markdown)
    kiddos = []
    for block in blocks:
        match block_to_block_type(block):
            case BlockType.P:       # HTMLNode(tag, value, children, props)  - all optional depending on type
                cleany_p = block.replace("\n", " ")
                newNode = ParentNode(tag="p", children=text_to_children(cleany_p))
                
            case BlockType.H:
                parts = block.split(" ", maxsplit=1)
                num = len(parts[0])
                t: str = f"h{num}"
                newNode = ParentNode(tag=t, children=text_to_children(parts[1]))
                
            case BlockType.Q: # tag = blockquote
                p_lines = []
                lines = block.splitlines()
                for line in lines:
                    clean_line = line.lstrip("> ")
                    p_lines.append(clean_line)
                new_block = "\n".join(p_lines)
                newNode = ParentNode(tag="blockquote", children=text_to_children(new_block))
                
            case BlockType.OL:  # outer tag = ol , inner tag = li
                p_lines = []
                lines = block.splitlines()
                for i, line in enumerate(lines):
                    clean_line = line[2:].strip()
                    p_lines.append(clean_line)
                child_nodes = []    
                for line in p_lines:
                    node = ParentNode(tag="li", children=text_to_children(line))
                    child_nodes.append(node)
                newNode = ParentNode(tag="ol", children=child_nodes)
            
            case BlockType.UL:  # outer tag = ul , inner tag = li
                p_lines = []
                lines = block.splitlines()
                for i, line in enumerate(lines):
                    clean_line = line[1:].strip()
                    p_lines.append(clean_line)
                child_nodes = []
                for line in p_lines:
                    node = ParentNode(tag="li", children=text_to_children(line))
                    child_nodes.append(node)
                newNode = ParentNode(tag="ul", children=child_nodes)
                
            case BlockType.C:       #tag = code, nested inside pre
                # make a new TEXT node with the raw text and texttype.code
                raw_text = block.removeprefix("```\n").removesuffix("```")
                text_node = TextNode(text=raw_text, text_type=TextType.CODE)
                newNode = ParentNode(tag="pre", children=[text_node_to_html_node(text_node)])
                # final structure = <pre><code>...</code></pre>

        kiddos.append(newNode)
    daddyNode = ParentNode(tag="div", children=kiddos)
    return daddyNode

## HELPER FUNC #1- takes string of text and returns a list of HTMLNodes that represent inline markdown  
def text_to_children(text) -> list[HTMLNode]:     #using existing functions 
    html_node_list = []
    text_node_list = text_to_textnodes(text)
    
    for node in text_node_list:
        html_node_list.append(text_node_to_html_node(node))
    
    return html_node_list # this is a list of all child/leaf nodes 

def extract_title(markdown: str) -> str:
    # find single "#" representing h1 header
    blocks = markdown_to_blocks(markdown)

    for block in blocks:
        if block.startswith("#"): # type is heading
            parts = block.split(" ", maxsplit=1) # separate text from ###'s
            if len(parts[0]) == 1:                                          # found the h1!
                return parts[1]
    # if no h1 found 
    raise Exception("no heading1 found")
    
def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    #read the markdown file at "from_path" and store in var
    with open(from_path, "r") as md:
        md_file = md.read()
    #read the template file at "template_path" and store in var
    with open(template_path, "r") as template:
        tmpl_file = template.read()
    
    #convert markdown to HTML string - markdown_to_html_node function AND .to_html() method
    new_html_node = markdown_to_html_node(md_file)
    new_content = new_html_node.to_html()
    
    # use extract_title func to grab the title of page
    new_title = extract_title(md_file)
    
    tmpl_file = tmpl_file.replace("{{ Title }}", new_title)
    tmpl_file = tmpl_file.replace("{{ Content }}", new_content)

    # modify "href" and "src" as needed for github pages
    tmpl_file = tmpl_file.replace('href="/', f'href="{basepath}')
    tmpl_file = tmpl_file.replace('src="/', f'src="{basepath}')

    # make sure destination folder exists
    dir_name = os.path.dirname(dest_path)
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)
    # Write the new full HTML page to a file at dest_path
    with open(dest_path, "w") as file:
        file.write(tmpl_file)
        
def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    files_list = os.listdir(dir_path_content)
    for file in files_list:
        namey = os.path.join(dir_path_content, file)
        # if file is a markdown file
        if os.path.isfile(namey) and namey.endswith((".md", ".MD")):
            base_filename = Path(file)
            new_file = base_filename.with_suffix(".html")
            new_path = os.path.join(dest_dir_path, new_file)
            generate_page(namey, template_path, new_path, basepath)

        elif os.path.isdir(namey):
            new_dir_path = namey
            new_dest_path = os.path.join(dest_dir_path, file)
            generate_pages_recursive(new_dir_path, template_path, new_dest_path, basepath)
    
    pass 