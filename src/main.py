import os
import shutil
import sys
from textnode import TextNode, TextType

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
    src_files = list(filter(lambda x: os.path.isfile(os.path.join(source_dir, x)), src_contents))
    src_dirs = list(filter(lambda x: not os.path.isfile(os.path.join(source_dir, x)), src_contents))
    for file in src_files:
        file_path = os.path.join(source_dir, file)
        print(f"copying {file_path} to {dest_dir}")
        shutil.copy(file_path, dest_dir)
    for directory in src_dirs:
        new_dest_dir = os.path.join(dest_dir, directory)
        print(f"creating {new_dest_dir}")
        os.mkdir(new_dest_dir)
        copy_directory_contents(os.path.join(source_dir, directory), new_dest_dir)

def main():
    try:
        clean_copy("static", "public")
    except Exception as e:
        print(f"Exception: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
