#!/usr/bin/env python3
from textnode import *
from blocks import *
import os, shutil


# PATHS
dir_path_static, dir_path_public = "static", "public"

content_dir = "content"
content_file = "index.md"
template_file = "template.html"
dest_dir = "public"
dest_filename = "index.html"

def main():
	## COPY OVER THE FILES
	funk_copy(dir_path_static, dir_path_public)

	# generate a page from content/index.md / using template.html / & write to public/index.html
	from_path = os.path.join(content_dir, content_file)
	template_path = template_file
	dest_path = os.path.join(dest_dir, dest_filename)
	generate_page(from_path, template_path, dest_path)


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

