## function to delimit raw markdown strings and create TextNodes
##
## nested inline elements are not supported! (for now)
from textnode import * 
from extractor import *

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    output_list = []
    for i in range(len(old_nodes)):
        # FIRST - attempt to split text type objects (only) for now:
        current = old_nodes[i]
        if current.text_type != TextType.TEXT:
            output_list.append(current)
            continue
        
        #split the string on the delimiter/s
        splitted = current.text.split(delimiter)
        
        # we can check validity based on number of delimiters, aka the length of 'splitted' (even = valid)
        if len(splitted) % 2 == 0:
            raise Exception("Invalid Markdown: delimiters must be in pairs")
        
        chunk_list = []
        for j in range(len(splitted)):
            blob = splitted[j]
            if blob == "":
                continue
            if j % 2 == 0:
                newNode = TextNode(blob, TextType.TEXT)
            else:
                newNode = TextNode(blob, text_type)
            chunk_list.append(newNode)
        
        output_list.extend(chunk_list)
    return output_list

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    #  "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)"
    split_imgs = []
    for i in range(len(old_nodes)):
        current = old_nodes[i]
        if current.text == "" or current.text == None:
            continue
        inner_list = []
        pooples = extract_markdown_images(current.text) # returns a list of tuples - 
        if len(pooples) == 0:
            newNode = TextNode(current.text, current.text_type)
            split_imgs.append(newNode)
            continue
        excerpt = current.text
        last: str = ""
        for j in range(len(pooples)):    # do we even need an inner loop? YES!
            img_alt, img_link = pooples[j]
            new_delim = f"![{img_alt}]({img_link})"
            first, rest = excerpt.split(new_delim, maxsplit=1)
            if first != "":
                nodeOne = TextNode(first, TextType.TEXT)
                inner_list.append(nodeOne)
            nodeTwo = TextNode(img_alt, TextType.IMAGE, img_link)
            inner_list.append(nodeTwo)
            excerpt = rest
            last = rest
        if last != "":
            lastNode = TextNode(last, TextType.TEXT)
            inner_list.append(lastNode)
        split_imgs.extend(inner_list)
    return split_imgs

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    split_links = []
    for i in range(len(old_nodes)):
        current = old_nodes[i]
        if current.text == "" or current.text == None:
            continue
        if current.text_type != TextType.TEXT:
            split_links.append(current)
            continue
        inner_list = []
        pooples = extract_markdown_links(current.text) # returns a list of tuples - 
        if len(pooples) == 0:
            newNode = TextNode(current.text, current.text_type)
            #inner_list.append(newNode)
            split_links.append(newNode)
            continue
        excerpt = current.text
        last: str = ""
        for j in range(len(pooples)):  
            link_text, link_url = pooples[j]
            new_delim = f"[{link_text}]({link_url})"
            first, rest = excerpt.split(new_delim, maxsplit=1)
            if first != "":
                nodeOne = TextNode(first, TextType.TEXT)
                inner_list.append(nodeOne)
            nodeTwo = TextNode(link_text, TextType.LINK, link_url)
            inner_list.append(nodeTwo)
            excerpt = rest
            last = rest
        if last != "":
            lastNode = TextNode(last, TextType.TEXT)
            inner_list.append(lastNode)
        split_links.extend(inner_list)
    return split_links

def text_to_textnodes(text: str) -> list[TextNode]:
    init_node = TextNode(text, TextType.TEXT)
    nodes_list = [init_node]
    if text == "":
        return []

    nodes_list = split_nodes_delimiter(nodes_list, delimiter="**", text_type=TextType.BOLD)
    nodes_list = split_nodes_delimiter(nodes_list, delimiter="_", text_type=TextType.ITALIC)
    nodes_list = split_nodes_delimiter(nodes_list, delimiter="`", text_type=TextType.CODE)
    nodes_list = split_nodes_image(nodes_list)
    nodes_list = split_nodes_link(nodes_list)
    
    return nodes_list
    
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
