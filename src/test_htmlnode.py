#!/usr/bin/env python3

import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode 

class TestHTMLNode(unittest.TestCase):
    
    ## NEWEST TESTS ARE PLACED AT THE TOP!
    
    ## Try addressing point 1 first, then run your tests. What happens when you test a ParentNode that has props, 
    # like ParentNode("div", [child], {"class": "container"})
    
    
    ## BOOTS TESTS FOR PARENT/LEAFNODE 
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
    
    def test_props(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
        dicty = {}
        dicty["href"] = "https://www.github.fake"
        node2 = LeafNode("a", "shitty link!", dicty)
        stringy = '<a href="https://www.github.fake">shitty link!</a>'
        self.assertEqual(node2.to_html(), stringy)
        
    def test_eq(self):
        node = HTMLNode(tag="")
        node2 = HTMLNode(tag=None, value=None, children=None, props=None)
        self.assertNotEqual(node.tag, node2.tag)
        self.assertEqual(node.value, node2.value)
        self.assertEqual(node.children, node2.children)
        self.assertEqual(node.props, node2.props)

    def test_not_eq(self):
        test_dict = {"apple": "juice", "banana": "pudding"}
        ballz_dict = {"ping pong": "small", "croquet": "medium", "futbol": "large", "basketball": "XL"}
        node = HTMLNode(value="hairy", tag="sweaty", props=test_dict)
        node2 = HTMLNode(tag="hairy", props=test_dict)
        node3 = HTMLNode(props=ballz_dict, value="hairy", tag="sweaty")
        self.assertEqual(node.tag, node3.tag)
        self.assertNotEqual(node.tag, node2.tag)
        self.assertEqual(node.props, node2.props)
        self.assertNotEqual(node.props, node3.props)
        self.assertNotEqual(node2.tag, node3.tag)
    
if __name__ == "__main__":
    unittest.main()


