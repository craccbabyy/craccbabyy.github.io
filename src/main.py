#!/usr/bin/env python3
from textnode import *
import os, shutil

# STATIC SITE GEN SUPPORTS THE FOLLOWING 6 TYPES OF MD BLOCKS:
	# paragraph, heading, code, quote, unordered list, ordered list

def main():
	# text = "this is a string of text"
	# text_type = TextType.BOLD
	# url = "homestarrunner.com"
	# newTextNode = TextNode(text, text_type, url)
	# print(f"new text node is: {newTextNode}")
	# src, dst = "other", "public"
	src, dst = "static", "public"
	funk_copy(src, dst)


def funk_copy(src, dst):		# testing - src = static/, dst = public/
    if os.path.exists(dst):
        shutil.rmtree(dst)	## if dst exists, delete it and start fresh
    os.mkdir(dst)
    # copy * from src into dst
    for item in os.listdir(src):	
        item_path = os.path.join(src, item)
        if os.path.isfile(item_path):
            # log the path of each file copied
            print(f"Copying {src} -> {dst}")
            shutil.copy(item_path, dst)
        elif os.path.isdir(item_path):
            dest_path = os.path.join(dst, item)
            funk_copy(item_path, dest_path)
        else:
            continue
    # log the path of each file copied
    
    # wire to main()

main() 

