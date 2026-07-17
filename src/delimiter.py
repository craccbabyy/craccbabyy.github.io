## function to delimit raw markdown strings and create TextNodes
##
## nested inline elements are not supported! (for now)
from textnode import * 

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
