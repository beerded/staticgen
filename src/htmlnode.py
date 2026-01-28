

class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        if not self.props:
            return ""
        propslist = []
        for k,v in self.props.items():
            propslist.append(f"{k}=\"{v}\"")
        return f" {' '.join(propslist)}"

    def __repr__(self):
        return f"<HTMLNODE> tag: {self.tag}\nvalue: {self.value}\nchildren: {self.children}\nprops: {self.props}"
