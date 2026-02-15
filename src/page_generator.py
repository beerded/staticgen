import os
from document import markdown_to_html_node, extract_title

def generate_page(from_path, template_path, dest_path, basepath):
    """
    Reads markdown file at `from path` and creates an html page at
    `dest_path` according to the template in `template_path`

    """
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    if not os.path.exists(from_path) or not os.path.isfile(from_path):
        raise ValueError(f"path {from_path} does not exist or is not a file")
    # TODO: Add a check to make sure the file either doesn't exist or if it does
    # exist, it is not actually a directory
    if not os.path.exists(template_path) or not os.path.isfile(template_path):
        raise ValueError(f"path {template_path} does not exist or is not a file")
    with open(from_path, 'r', encoding="utf-8") as f:
        md = f.read()
    with open(template_path, 'r', encoding="utf-8") as f:
        template = f.read()

    html_node = markdown_to_html_node(md)
    html_string = html_node.to_html()
    title = extract_title(md)
    page_html = template.replace("{{ Title }}", title)
    page_html = page_html.replace("{{ Content }}", html_string)
    page_html = page_html.replace("href=\"/", f"href=\"{basepath}")
    page_html = page_html.replace("src=\"/", f"src=\"{basepath}")

    if not os.path.exists(os.path.dirname(dest_path)):
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, 'w', encoding="utf-8") as f:
        f.write(page_html)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    """
    Crawl every entry in the `content` directory

    Generates a new .html file using the template file found in `template_path`

    """
    items = os.listdir(dir_path_content)
    for item in items:
        item_path = os.path.join(dir_path_content, item)
        if os.path.isfile(item_path):
            if item_path[-3:] == ".md":
                dest_path = os.path.join(dest_dir_path, item)
                dest_path = f"{dest_path[:-3]}.html"
                generate_page(item_path, template_path, dest_path, basepath)
        else:
            dest_path = os.path.join(dest_dir_path, item)
            generate_pages_recursive(item_path, template_path, dest_path, basepath)

