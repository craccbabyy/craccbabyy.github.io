#!/usr/bin/env python3
import os, sys, shutil
from textnode import *
from blocks import *

# PATHS
#dest_filename = "index.html"
#content_file = "index.md"
dest_dir = "docs"       # changed from public
dir_path_static, dir_path_public = "static", dest_dir
content_dir = "content"
template_file = "template.html"

def main():
    # use sys.argv to grab the first CLI argument, save it as the basepath, pass to "generate...()"
    basepath = sys.argv[1]
    
    ## COPY OVER THE FILES
    funk_copy(dir_path_static, dir_path_public)
    dir_path_content, template_path, dest_dir_path = content_dir, template_file, dest_dir 
    ## was:                  content_dir        ""      ""     dest_dir
    generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath)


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

