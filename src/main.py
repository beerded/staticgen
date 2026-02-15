import os
import shutil
import sys
from textnode import TextNode, TextType
from page_generator import generate_pages_recursive

DESTINATION = "docs"

def clean_copy(source_dir, dest_dir):
    # Delete the existing contents first
    delete_directory_contents(dest_dir)
    copy_directory_contents(source_dir, dest_dir)

def delete_directory_contents(directory_path):
    if not os.path.exists(directory_path):
        raise ValueError(f"Path not found: {directory_path}")
    if not os.path.isdir(directory_path):
        raise ValueError(f"{directory_path} is not a directory")
    contents = os.listdir(directory_path)
    for item in contents:
        item_path = os.path.join(directory_path, item)
        if os.path.isfile(item_path):
            os.remove(item_path)
        elif os.path.isdir(item_path):
            shutil.rmtree(item_path)
        else:
            raise Exception(f"Unexpected filetype: {directory_path}")

def copy_directory_contents(source_dir, dest_dir):
    if not os.path.exists(source_dir):
        raise ValueError(f"Source directory not found: {source_dir}")
    if not os.path.isdir(source_dir):
        raise ValueError(f"{source_dir} is not a directory")
    if os.listdir(dest_dir) != []:
        raise ValueError(f"Error, {dest_dir} has not been properly cleaned")
    src_contents = os.listdir(source_dir)
    for item in src_contents:
        src_path = os.path.join(source_dir, item)
        dest_path = os.path.join(dest_dir, item)
        if os.path.isfile(src_path):
            print(f"copying {src_path} to {dest_path}")
            shutil.copy(src_path, dest_path)
        else:
            print(f"creating {dest_path}")
            os.mkdir(dest_path)
            copy_directory_contents(src_path, dest_path)

def main():
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    try:
        print(f"Basepath: {basepath}")
        clean_copy("static", DESTINATION)
        generate_pages_recursive("content", "template.html", DESTINATION, basepath)
    except ValueError as e:
        print(f"ValueError: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Exception: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
