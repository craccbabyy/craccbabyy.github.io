from typing import Optional

class HTMLNode:
    def __init__(self, tag: Optional[str] = None, value: Optional[str] = None, children: Optional[list['HTMLNode']] = None, props: Optional[dict] = None):
        self.tag = tag
        self.value = value 
        self.children = children 
        self.props = props 
    
    def __repr__(self):  # useful for debugging
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"
    
    def to_html(self):
        raise NotImplementedError("feature not implemented") # child classes will override this!!

    def props_to_html(self):
        # should return f-string representing HTML attributes of the node
        if self.props == None or self.props == {}:
            return ""
        else:
            prop_str = ""
            # this_doesnt_work_here = " ".join([f'{k}="{v}"' for k, v in self.props.items()])
            for k, v in self.props.items():
                formatted = f' {k}="{v}"'
                prop_str += formatted
        return prop_str

## CHILD CLASS
class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str, props: Optional[dict] = None):
        super().__init__(tag, value, None, props)
    
    def __repr__(self):  # useful for debugging
        return f"LeafNode({self.tag}, {self.value}, {self.props})"
    
    def to_html(self):
        # renders a leaf node as an HTML string
        if self.value == None:
            raise ValueError("LeafNode MUST have Value set")
        if self.tag == None:
            return str(self.value)
        else:
            # render html tag - not sure how to do this
            props_string = self.props_to_html()
            return f"<{self.tag}{props_string}>{self.value}</{self.tag}>"
        
class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list, props: Optional[dict] = None):
        super().__init__(tag, None, children, props)
    
    def to_html(self):
        if self.tag == None:
            raise ValueError("must have a tag")
        if self.children == None:
            raise ValueError("children are not optional!")

        ## build a string representing the tag of the node AND its children 
        r_string = ""
        
        ## OPENING TAG
        props_string = self.props_to_html()
        r_string += f"<{self.tag}{props_string}>"
        
        # iterate over all children and call to_html() on each (recursive call)
        for child in self.children:
            r_string += child.to_html()
        
        ## CLOSING TAG
        r_string += f"</{self.tag}>"
        
        return r_string
    